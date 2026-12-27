# 移动端宿主与构建

- **平台通道。** 修改 Flutter 通道名、方法、字段或错误语义时，核对 Dart 与使用该通道的 Android、iOS 宿主。用受影响的调用走通双方，记录实际验证的宿主与结果。只运行 Dart 模拟测试时，标明宿主通信待验证。[Flutter 平台通道](https://docs.flutter.dev/platform-integration/platform-channels) · [插件测试](https://docs.flutter.dev/testing/plugins-in-tests)
- **页面生命周期。** Flutter 异步回调需要操作页面时，确认对应的 BuildContext 仍然有效。用请求完成前退出页面的场景验证返回后的行为。[BuildContext.mounted](https://api.flutter.dev/flutter/widgets/BuildContext/mounted.html)
- **构建范围。** 修改 Android 渠道资源、Manifest 或混淆配置时，从项目的渠道、构建类型和源码集确定受影响的变体，运行能处理该改动的构建任务。修改 iOS target 或构建配置时，选择包含该 target 的 scheme 和对应 configuration。报告实际构建的组合及未覆盖项。[Android 构建变体](https://developer.android.com/build/build-variants)
