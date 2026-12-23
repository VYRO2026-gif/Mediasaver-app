
[app]

title = MediaSaver
package.name = mediasaver
package.domain = org.example

source.dir = .
source.include_exts = py,kv,png,jpg,jpeg,atlas,json,ttf
version = 0.1.0

# Pin Python and host Python to the same version
requirements = python3==3.12.9,hostpython3==3.12.9,kivy

orientation = portrait
fullscreen = 0

# Android permissions
android.permissions = INTERNET,POST_NOTIFICATIONS

# Android SDK configuration
android.api = 35
android.minapi = 24
android.ndk_api = 24
android.archs = arm64-v8a
android.accept_sdk_license = True
android.skip_update = False

# Python-for-Android configuration
p4a.branch = master
p4a.bootstrap = sdl2

[buildozer]
log_level = 2
warn_on_root = 1
