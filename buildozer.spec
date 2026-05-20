[app]
title = SAM PREDICTION
package.name = sampridection
package.domain = org.sam
source.dir = .
source.include_exts = py,png,jpg,kv,atlas
version = 16.2
requirements = python3,kivy==2.3.0,requests
android.api = 33
android.minapi = 21
android.archs = arm64-v8a,armeabi-v7a
android.accept_sdk_license = True
p4a.branch = master
p4a.bootstrap = sdl2

[buildozer]
log_level = 2
