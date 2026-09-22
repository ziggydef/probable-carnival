[app]
title = AI Assistant
package.name = aichat
package.domain = org.ziggy

source.include_exts = py,png,jpg,kv,atlas,txt

version = 1.0
requirements = python3,kivy,kivymd,pillow,openai,requests,urllib3,certifi,charset-normalizer,idna

orientation = portrait
fullscreen = 1

icon.filename = %(source.dir)s/icon.png
presplash.filename = %(source.dir)s/splash.png

android.permissions = INTERNET
android.api = 33
android.minapi = 21
android.archs = arm64-v8a, armeabi-v7a

android.logcat_filters = *:S python:D