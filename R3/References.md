# 规格依据与验证边界

|项目|可复查的资料|本版采用方式|
|---|---|---|
|打印机|[Bambu Studio P2S 0.4 喷嘴配置](https://github.com/bambulab/BambuStudio/blob/master/resources/profiles/BBL/machine/Bambu%20Lab%20P2S%200.4%20nozzle.json) · [继承配置](https://github.com/bambulab/BambuStudio/blob/master/resources/profiles/BBL/machine/fdm_bbl_3dp_001_common.json)|名义成型空间 256 × 256 × 256 mm。另检查切片器实际禁区、支撑和边缘。|
|建模|[Sculta](https://github.com/wrong-nebula/sculta) · [Manifold](https://github.com/elalish/manifold) · [trimesh](https://trimesh.org/)|详见 CAD 文件夹。板型按用户尚未选臂的情况设计。|
|主控|[开发板参考](https://stm32-base.org/boards/STM32F407VET6-STM32F4XX-M.html) · [ST 芯片资料](https://www.st.com/resource/en/datasheet/stm32f407ve.pdf) · [烧录工具](https://www.st.com/en/development-tools/stm32cubeprog.html)|只按 8 MHz 的指定板型准备。实物排针以丝印和板图为准。|
|系统|[RT-Thread v5.1.0](https://github.com/RT-Thread/rt-thread/releases/tag/v5.1.0)|保留上游许可及改编 BSP，见 Software。|
|驱动|[TB6612FNG 模块参考](https://www.pololu.com/product/713) · [低功耗电机示例](https://www.pololu.com/product/4885)|示例用于说明电流等级，未认定淘宝同名电机等效，0.9 A 为本设计预筛值。|
|传感器|[HC-SR04 资料](https://cdn.sparkfun.com/datasheets/Sensors/Proximity/HCSR04.pdf) · [Echo 电平](https://learn.adafruit.com/ultrasonic-sonar-distance-sensors/pinouts) · [TCRT5000](https://www.vishay.com/docs/83760/tcrt5000.pdf)|裸元件和模块有差异，按实物核对安装孔与输出极性。|

用户提供的方向四分阶段方案用于安排开发顺序与部分预算，原资料包中的工程经调整用于 R3。形态参考用户提供的家用圆盘机器人图片，外形和尺寸独立设计。尚未取得正式赛题，不能证明本方案满足比赛尺寸、机制和评分规则。

预算为试制规划。A01–05 延续早期方案的板卡和成套驱动估算，球轮按两只计。A06–20 为按电池规格、紧固件、材料卷数和吸尘风机与边刷调整的预留金额。链接是淘宝关键词检索，未确认实时库存、商品编号或价格。高风险错购项请先索取尺寸图、堵转电流、供电范围和退换条件。
