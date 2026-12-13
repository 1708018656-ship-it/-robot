# 算法与固件 · R3

目标为 DevEBox STM32F407VET6 V2.0、8 MHz HSE。使用 RT-Thread v5.1.0 标准版子集，基于上游 4f7940167d172858e37373bc330c7093e8765d5b。板级工程沿用探索者目录名，已按 VE 修改链接容量、时钟和外设。请按 R3 的 Wiring.csv 接信号，参考手册接电源。

1. 未接电机和电池时先用 ST-Link 经 SWD 在 0x08000000 写入 R3_F407VE.bin，校验后复位。串口 115200 8N1，无流控，命令回车结束。使用现成串口助手即可。
2. 调整参数请解压 R3_GCC_source.zip 到独立英文路径。安装 Arm GNU Toolchain、Newlib 和 Python，运行 `python -m pip install scons==4.8.1 kconfiglib`。进入包内 bsp/stm32/stm32f407-atk-explorer，修改 applications/config.h。不要继承其他工程的 RTT_ROOT、RTT_CC。
3. Linux 使用下方命令。Windows PowerShell 可用 `$env:RTT_EXEC_PATH = Split-Path (Get-Command arm-none-eabi-gcc).Source` 再执行 `scons -j4`。只验证了 Linux 构建。输出 rtthread.bin 仍写到同一地址。

```sh
export RTT_EXEC_PATH="$(dirname "$(command -v arm-none-eabi-gcc)")"
scons -j4
```

本次交叉编译完成，bin 91832 字节。在上述 BSP 目录中，将本目录的 test.c 复制到 BSP 根部，另用电脑原生 GCC 做离线测试。不要放进 applications。

```sh
gcc -std=c11 -Wall -Werror -Iapplications applications/logic.c test.c -o test
./test
```

默认参数下通过 600 组不同时间的保护输入注入、单轮失脉冲、超速、连续受阻、转向超时、仅吸尘模式、边刷单测、故障停刷、延时启动、点动、风机、巡航、转向、保护锁定、测距丢失、无脉冲、方向错误、超时测试。纯逻辑测试无法验证针脚、实际电机、供电和传感器。

| 命令 | 作用 |
|---|---|
| bot status / bot zero | 读状态 / 空闲时清编码器计数。两条命令分开发送 |
| bot F、bot B、bot L、bot R | 前后左右点动，约 0.2 s，先架空 |
| bot stop | 停机，解除故障状态前先排查原因 |
| bot brush | PD0 单测边刷 2 秒，state=6。风机保持关闭 |
| bot fan | 单测风机 5 秒 |
| bot run 2 | 巡航直行只开风机，用于同一路径的吸扫对照试验 |
| bot run 0、bot run 1 | 分别为巡航、巡航直行时吸扫，边刷比风机晚约半秒启动，单次最长约 60 秒 |

state 值 0 空闲、1 点动、2 风机、3 前进、4 转向、5 故障。err 值 0 正常、1 触碰或防跌、2 无有效回波、3 编码器无计数、4 转向超时、5 运行时间到、6 编码器方向错误、7 连续转向仍受阻、8 估算轮速连续过高、9 活动期间控制间隔超过 40 ms。自动巡航中距离小于 330 mm 时原地右转，默认目标约 90°。单探头有盲区，连续三次转向且未连续直行满约 1 秒，再次受阻会停机，禁止在楼梯、台边和人宠附近运行。点动不检查前向距离。

R3 删除了自制舵机臂引脚与指令。外购臂的控制协议、运动轨迹和拾瓶联动需选型后实现。不要混刷 R1 或 R2。

### 保护与现场验证

R3 假定 RT_TICK_PER_SECOND=1000，8 MHz HSE。10 ms 循环，当前 CPR=1496 为占位。先实测校准后再落地。活动时连续五个采样超过约 170 mm/s 会报超速，低分辨率编码器需重新评估阈值。近障持续出现最多连续转向三次。有效回波丢失超过约 160 ms 停车。无回波并非前方畅通，空旷区域可能因此停机。

独立看门狗由控制线程启动并喂狗，预分频 64，重载 399。按 32 kHz 约 0.8 秒，实际随 LSI 变化。仅作为卡死恢复，不能替代物理停止或保证停距。初始化阶段尚未启用，必须先接 PE13、PD0、PD1 外部下拉。复位试验先断开动力电源、观察逻辑输出，调试器冻结看门狗时请另行验证。参考 [ST RM0090](https://www.st.com/resource/en/reference_manual/dm00031020.pdf) 的 IWDG 章节。

离线 test.c 验证了三种巡航模式下各 200 个时刻的保护输入、超速、单轮失计数、反向、连续受阻、转向超时等。仅测试 logic.c，未覆盖实物串口、IRQ、调度延迟、看门狗和电机惯性。建议在 Linux 测试命令中另加 -fsanitize=undefined。旧版 run 2 含义已变，R3 仅用于风机对照。任何旧控制台都不建议混用。
