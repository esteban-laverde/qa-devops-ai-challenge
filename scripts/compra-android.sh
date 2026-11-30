#!/usr/bin/env bash
set -euo pipefail
export ANDROID_SERIAL
ANDROID_SERIAL=$(adb get-serialno)
version=$(adb shell dumpsys package com.android.chrome | sed -n 's/.*versionName=\([0-9.]*\).*/\1/p' | head -1)
if [[ -z "$version" ]]; then
  echo "La imagen Android no contiene Chrome" >&2
  exit 1
fi
build=${version%.*}
if (( ${version%%.*} >= 115 )); then
  driver_version=$(curl -fsSL --retry 3 "https://googlechromelabs.github.io/chrome-for-testing/LATEST_RELEASE_$build")
  url="https://storage.googleapis.com/chrome-for-testing-public/$driver_version/linux64/chromedriver-linux64.zip"
else
  driver_version=$(curl -fsSL --retry 3 "https://chromedriver.storage.googleapis.com/LATEST_RELEASE_$build")
  url="https://chromedriver.storage.googleapis.com/$driver_version/chromedriver_linux64.zip"
fi
dir=$(mktemp -d)
trap 'rm -rf "$dir"' EXIT
curl -fsSL --retry 3 "$url" -o "$dir/driver.zip"
unzip -q "$dir/driver.zip" -d "$dir"
export ANDROID_CHROMEDRIVER
ANDROID_CHROMEDRIVER=$(find "$dir" -type f -name chromedriver -print -quit)
chmod +x "$ANDROID_CHROMEDRIVER"
echo "Chrome Android $version y ChromeDriver $driver_version"
cd SeleniumPomLab
CUCUMBER_FILTER_TAGS=@compra_android bash gradlew test --tests '*CucumberTestRunner'
