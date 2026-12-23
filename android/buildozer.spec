
[app]

title = MediaSaver
package.name = mediasaver
package.domain = org.example

source.dir = .
source.include_exts = py,kv,png,jpg,jpeg,atlas,json,ttf
version = 0.1.0

requirements = python3,kivy

orientation = portrait
fullscreen = 0

# Android permissions
android.permissions = INTERNET,POST_NOTIFICATIONS

# Android SDK configuration
android.api = 35
android.minapi = 24
android.archs = arm64-v8a
android.accept_sdk_license = True
android.skip_update = True

# Python-for-Android configuration
p4a.bootstrap = sdl2

# Buildozer configuration
[buildozer]
log_level = 2
warn_on_root = 1
