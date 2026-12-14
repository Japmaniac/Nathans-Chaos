
[app]

title = Nathan's Chaos
package.name = nathanschaos
package.domain = org.nathanschaos

source.dir = .
source.include_exts = py,png,jpg,kv,atlas

version = 1.0.0

requirements = python3,kivy==2.3.2

orientation = portrait
fullscreen = 0

[buildozer]

log_level = 2
warn_on_root = 1

[android]

android.api = 35
android.minapi = 23
android.archs = arm64-v8a
android.accept_sdk_license = True
