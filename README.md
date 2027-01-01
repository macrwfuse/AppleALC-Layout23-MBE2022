# AppleALC Layout 23 for MateBook E 2022 (DRC-WXX)

通过 GitHub Actions 在 macOS runner 上用 Xcode 从上游 AppleALC 源码构建，把 MateBook E 2022
专用的 CX11970 layout 23 编进 AppleALC.kext。

## layout23 相对 2023 原版的关键改动
1. 在 DspVolume 后插入 `DspGainStage (+10dB)`：
   `DspVolume → DspGainStage → Dsp2To4Splitter → Dsp4ChOutput`
   2022 没有 FS2119 外置功放，原版 DSP 音量曲线（-183.5dB..0dB / 74 级）导致 50% 音量几乎无声。
2. `IntSpeaker` 增加 `DefaultVolume = 4293722112`、`MaximumBootBeepValue = 64`。

## 用法
1. 推到 GitHub（public 或 private 仓库均可）
2. Actions → Build AppleALC for MateBook E 2022 → Run workflow
3. 下载 artifact `AppleALC-Layout23-MBE2022` 里的 zip，替换 EFI 的 `EFI/OC/Kexts/AppleALC.kext`
4. 仍需 SimpleHDA（MinKernel 25.0.0）+ HDEF `layout-id=23`

## 备注
- 需要 `SimpleHDA`（Tahoe 无 AppleHDA）。若 50% 仍偏小，改 `layout23.xml` 里
  DspGainStage 的 `ParameterInfo` 2/3 值（1078616770 = +10dB），换成 +16dB = 6.3096 = 1087178240。
- 平衡滑块需要 PathMap 里 N34 发布 PublishVolume（当前 Platforms23.xml 保持上游原样）。
