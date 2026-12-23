[app]
title = MediaSaver
package.name = mediasaver
package.domain = org.example
source.dir = .
source.include_exts = py,kv,png,jpg,atlas,json,ttf
version = 0.1.0
requirements = python3,kivy
orientation = portrait
fullscreen = 0

# Add permissions only when the corresponding Android feature is implemented.
android.permissions = INTERNET,POST_NOTIFICATIONS
android.api = 35
android.minapi = 23
android.archs = arm64-v8a
android.accept_sdk_license = True

# Buildozer/python-for-Android toolchain settings
p4a.bootstrap = sdl2

[buildozer]
log_level = 2
warn_on_root = 1
