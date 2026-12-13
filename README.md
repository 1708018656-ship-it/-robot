# 拾尘 R3 · 圆盘式扫地抓取小车

**[下载 R3 完整资料包](https://github.com/1708018656-ship-it/-robot/raw/refs/heads/main/Shichen-R3.zip)** · [十一页图解手册和 1∶1 孔位图](R3/Guide.pdf) · [下载 P2S 打印零件包](https://github.com/1708018656-ship-it/-robot/raw/refs/heads/main/P2S-STL.zip) · [打印顺序和数量](R3/Print.md) · [逐件查看 STL](R3/Print) · [可修改模型源码](R3/CAD)

**先看 [工程评审与采购条件](R3/Engineering.md) · [实测记录](R3/Acceptance.csv) · [离线试算页](R3/Check.html) · [分件用料](R3/Filament.csv)**

当前可做台架试制。先按 25、26 号小试板验证接口，电机扭矩、风机和电池没有实测前暂缓整车下单。

**升级重点**　双边刷和独立电机杯、108 mm 居中吸口、薄型涡轮风机座、雷达安装预留。先看手册第 8 页核对外购件。雷达和上位机暂不买。

![圆盘机身与外购臂安装示意](R3/Preview/Robot.jpg)

**机身直径 360 mm，顶盖距地 99 mm。** 深灰四片外壳遮住车轮、控制板和吸尘组件。顶部安装板可拆换。外购机械臂仅用于展示位置，未确定型号，抓取与折叠能力待选型。机身未包含基站。独立巡航和吸尘固件已编译并通过离线逻辑测试，实物装配、吸力和比赛要求有待验证。

|只查看装配位置|按需打印|
|---|---|
|[带臂整机 STL](R3/Preview/Shichen-R3-assembly.stl) · [无臂车身 STL](R3/Preview/Shichen-R3-body.stl)|[27 个分件文件](R3/Print) · [用量和尺寸](R3/PrintList.csv)|
|外购件为示意包络，整机不能整盘打印|顶板 15、20、21 三选一。00、13、24–26 为选配或试件|

| 无臂车身 | 内部布局 | 底部结构 |
|---|---|---|
| ![无臂](R3/Preview/Clean.jpg) | ![内部](R3/Preview/Deck.jpg) | ![底部](R3/Preview/Under.jpg) |

## 两组采购，一组一张表

|负责人|在线查看及淘宝搜索|可编辑 Excel|费用口径|
|---|---|---|---|
|A 小车|[20 项材料](R3/Buy-Car.md)|[下载小车表](https://github.com/1708018656-ship-it/-robot/raw/refs/heads/main/R3/Buy-Car.xlsx)|约 667 元，含两卷耗材，先买 88 元的主控与调试件|
|B 机械臂|[成品臂整套](R3/Buy-Arm.md)|[下载机械臂表](https://github.com/1708018656-ship-it/-robot/raw/refs/heads/main/R3/Buy-Arm.xlsx)|待询整套价，免购单独舵机和爪件|

同组网页和 Excel 是同一张清单。淘宝链接为搜索入口，尚未确认店铺报价和在售状态。已有 TB6612、P2S 和基础工具沿用。预算未计运费、补打、工具和机械臂。

[算法、固件与工程](R3/Software) · [信号接线表](R3/Wiring.csv) · [转接板投影图](R3/CAD/Dock.svg)

[设计资料与验证边界](R3/References.md) · [文件校验值](R3/SHA256.txt)

[R2 历史版](R2) 和 [R1 历史版](Archive/R1) 仅供追溯。R1 的自制臂清单、固件及结构件不适用于本版。
