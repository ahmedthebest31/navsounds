# navSounds

navSounds 是一款 NVDA 插件，在浏览和打字时播放声音：每落到一种元素上都有不同的声音，每次按键都有键盘声。两者都可以更改。

## 关于插件

这个想法来自 Tyler Spivey 已停止维护的 "objsounds" 插件。它很久没有更新，所以本插件延续了这个想法，并跟随 NVDA 的变化。

由 Ahmed Samy（AhmedTheBest）制作，ahmedthebest31@gmail.com，mesteranas 参与贡献。

- [GitHub](https://github.com/ahmedthebest31/navsounds)
- [捐赠](https://www.paypal.me/ahmedthebest31)

## 功能

- 为落到的元素播放角色和状态对应的声音：按钮、链接、标题、复选框、列表项等。
- 打字时的键盘声音，可自选声音包。
- 设置页面，用于选择声音包、音量和其它选项。
- 可以从 .zip 文件导入自己的声音包。
- 更多声音包可从声音商店下载。
- 适用于 NVDA 2019.3 及更高版本，运行于 Windows。

## 快捷键

NVDA+alt+n 开关对象声音。按两次切换打字声音，对象声音保持不变。

可以在 NVDA 菜单、首选项、输入手势、导航音效中指定其它按键。

## 设置

NVDA 菜单、首选项、设置、导航音效。

- 元素声音包和打字声音包，各有一个试听按钮。
- 音量。
- 是否在播放声音时朗读元素的角色和状态。
- 鼠标悬停时的声音，以及播放前的等待时间。
- 用方向键移动时是否播放导航声音。
- 打字声音是否只限于文本框。
- 打开商店、从 .zip 导入声音包、打开已导入的声音包文件夹或自带声音文件夹的按钮。

## 声音包

声音包是一个存放 wav 文件的文件夹：每种元素一个声音，或者一套键盘声音。插件自带若干声音包。

- 想要更多，请打开[声音商店](https://ahmedthebest31.github.io/navsounds/store/)下载，或按设置中的商店按钮。
- 安装时，在设置中按"导入声音主题..."，选择下载的 .zip，说明其中是哪类声音，然后在列表中选择新的声音包并保存。
- 导入的声音包保存在 NVDA 配置文件夹中，更新插件后仍然保留。

## 安装

如果 NVDA 已安装在电脑上：

1. 从[发布页面](https://github.com/ahmedthebest31/navsounds/releases/)下载最新版本。
2. 打开下载的文件并确认安装。
3. NVDA 会自动重启，navSounds 即可使用。

如果使用 NVDA 便携版：

1. 从[发布页面](https://github.com/ahmedthebest31/navsounds/releases/)下载最新版本。
2. 打开 NVDA。
3. NVDA 菜单、工具、管理插件。
4. 按"安装"并选择下载的文件。
5. 重启 NVDA。

想了解新版本有哪些变化，请看 GitHub 上的发布页面，或 NVDA 在有插件更新时弹出的更新对话框中的"新增功能"部分。

## 参与

欢迎在 [GitHub](https://github.com/ahmedthebest31/navsounds) 上报告问题、提出想法和提交拉取请求。特别感谢 [mesteranas](https://github.com/mesteranas/) 对本插件的贡献。
