# Part 7B – Mobile Testing: Android, adb & Appium (Week 10, optional deep-dive)

You already test Android apps. This part turns that experience into interview-ready knowledge.

## 7B.1 Types of mobile apps

| Type | Built with | How to automate |
|---|---|---|
| Native | Kotlin/Java (Android), Swift (iOS) | Appium (UiAutomator2 / XCUITest), Espresso, XCUITest |
| Hybrid | Web view inside a native shell (Ionic, Cordova, WebView apps) | Appium, switching between NATIVE_APP and WEBVIEW contexts |
| Cross-platform | React Native, Flutter | Appium (Flutter driver for Flutter), Detox for React Native |
| Mobile web | Website in a phone browser | Playwright device emulation; real browsers on cloud grids |

## 7B.2 Mobile test checklist (what interviewers expect you to mention)

- [ ] Install, upgrade (data kept?), uninstall, reinstall
- [ ] Different OS versions, screen sizes, densities, notches; portrait/landscape
- [ ] Permissions: allow, deny, "don't ask again", revoke later in settings
- [ ] Interruptions: incoming call, SMS, notification, alarm, low battery, app switching
- [ ] Network: Wi-Fi ↔ mobile data switch, offline, slow 3G, airplane mode mid-action
- [ ] Background/foreground: state kept after returning? session timeout?
- [ ] Push notifications: received, tapped (deep link opens the right screen), when app killed
- [ ] Deep links / App Links open the correct screen; invalid links handled
- [ ] Gestures: tap, long press, swipe, pinch, scroll; keyboard covering fields
- [ ] Performance: launch time, memory, battery, app size, crashes/ANRs (App Not Responding)
- [ ] Security: data stored securely (no tokens in plain SharedPreferences), API calls over HTTPS, no secrets in the APK, root/jailbreak handling
- [ ] Accessibility: TalkBack/VoiceOver labels, font scaling
- [ ] Localisation, time zones, date formats
- [ ] Payments / in-app purchases in sandbox

## 7B.3 adb – Android Debug Bridge commands

| Command | Purpose |
|---|---|
| `adb devices` | List connected devices/emulators |
| `adb install app.apk` / `adb install -r app.apk` | Install / reinstall keeping data |
| `adb uninstall com.example.app` | Uninstall |
| `adb shell pm list packages example` | Find the package name (filters by text) |
| `adb shell am start -n com.example.app/.MainActivity` | Launch an activity |
| `adb shell am force-stop com.example.app` | Kill the app |
| `adb shell pm clear com.example.app` | Clear app data (fresh state) |
| `adb logcat` / `adb logcat -d > log.txt` | Device logs / save logs |
| `adb logcat *:E` | Errors only |
| `adb shell screencap -p /sdcard/s.png` + `adb pull /sdcard/s.png` | Screenshot |
| `adb shell screenrecord /sdcard/v.mp4` | Record screen |
| `adb shell am start -a android.intent.action.VIEW -d "https://app.example.com/item/5"` | Test a deep link |
| `adb shell input text "hello"` / `adb shell input keyevent 4` | Type text / press Back |
| `adb shell dumpsys battery set level 5` | Simulate low battery |
| `adb shell svc wifi disable` | Turn Wi-Fi off |
| `adb shell pm grant com.example.app android.permission.CAMERA` | Grant a permission |
| `adb connect 192.168.1.20:5555` | Wireless debugging |


**Logcat tip for bug reports:** reproduce the crash, then `adb logcat -d > crash.txt` and search for `FATAL EXCEPTION` – attach the stack trace to the bug.

## 7B.4 Appium architecture

```text
Test code (Java/Python/JS)  --HTTP (W3C WebDriver)-->  Appium server  -->  Driver (UiAutomator2 / XCUITest)  -->  Device/emulator
```

- **Appium 2** installs drivers separately: `npm i -g appium` then `appium driver install uiautomator2`.
- **Capabilities** tell Appium what to start:

```json
{
  "platformName": "Android",
  "appium:automationName": "UiAutomator2",
  "appium:deviceName": "emulator-5554",
  "appium:app": "C:/apps/demo.apk",
  "appium:appPackage": "com.example.app",
  "appium:appActivity": ".MainActivity",
  "appium:noReset": true
}
```

- **Appium Inspector** shows the element tree and suggests locators.

## 7B.5 Mobile locators (best first)

| Locator | Example |
|---|---|
| Accessibility ID | `AppiumBy.accessibilityId("login_button")` – content-desc (Android) / accessibilityIdentifier (iOS) |
| ID (resource-id) | `By.id("com.example.app:id/username")` |
| UiAutomator (Android) | `AppiumBy.androidUIAutomator("new UiSelector().text(\"Login\")")` |
| iOS predicate / class chain | `AppiumBy.iOSNsPredicateString("label == 'Login'")` |
| XPath | Slow and fragile – last resort |

## 7B.6 Appium sample (Java + TestNG)

```java
public class LoginMobileTest {
    AndroidDriver driver;

    @BeforeMethod
    public void setUp() throws Exception {
        UiAutomator2Options options = new UiAutomator2Options()
            .setDeviceName("emulator-5554")
            .setApp("C:/apps/demo.apk")
            .setNoReset(false);
        driver = new AndroidDriver(new URL("http://127.0.0.1:4723"), options);
        driver.manage().timeouts().implicitlyWait(Duration.ZERO);
    }

    @Test
    public void validLogin() {
        WebDriverWait wait = new WebDriverWait(driver, Duration.ofSeconds(15));
        wait.until(ExpectedConditions.visibilityOfElementLocated(AppiumBy.accessibilityId("username"))).sendKeys("asha");
        driver.findElement(AppiumBy.accessibilityId("password")).sendKeys("secret");
        driver.findElement(AppiumBy.accessibilityId("login")).click();
        Assert.assertTrue(wait.until(ExpectedConditions.visibilityOfElementLocated(AppiumBy.accessibilityId("home"))).isDisplayed());
    }

    @AfterMethod
    public void tearDown() { if (driver != null) driver.quit(); }
}
```

**Python (pytest) equivalent:**

```python
from appium import webdriver
from appium.options.android import UiAutomator2Options
from appium.webdriver.common.appiumby import AppiumBy

def test_login():
    opts = UiAutomator2Options().load_capabilities({
        "platformName": "Android", "appium:deviceName": "emulator-5554", "appium:app": "C:/apps/demo.apk"})
    driver = webdriver.Remote("http://127.0.0.1:4723", options=opts)
    try:
        driver.find_element(AppiumBy.ACCESSIBILITY_ID, "username").send_keys("asha")
        driver.find_element(AppiumBy.ACCESSIBILITY_ID, "login").click()
        assert driver.find_element(AppiumBy.ACCESSIBILITY_ID, "home").is_displayed()
    finally:
        driver.quit()
```

## 7B.7 Gestures and contexts

```java
// swipe / scroll (W3C actions are verbose; Appium 2 offers mobile: commands)
driver.executeScript("mobile: swipeGesture", Map.of("left", 100, "top", 500, "width", 600, "height", 600, "direction", "up", "percent", 0.75));
driver.findElement(AppiumBy.androidUIAutomator(
    "new UiScrollable(new UiSelector().scrollable(true)).scrollIntoView(new UiSelector().text(\"Settings\"))"));
driver.executeScript("mobile: longClickGesture", Map.of("elementId", ((RemoteWebElement) el).getId(), "duration", 1000));

// hybrid apps: switch to the web view
Set<String> contexts = driver.getContextHandles();       // [NATIVE_APP, WEBVIEW_com.example.app]
driver.context("WEBVIEW_com.example.app");
driver.context("NATIVE_APP");

// app state
driver.runAppInBackground(Duration.ofSeconds(5));
driver.terminateApp("com.example.app");
driver.activateApp("com.example.app");
driver.rotate(ScreenOrientation.LANDSCAPE);
```

## 7B.8 Mobile interview questions

| Question | Short answer |
|---|---|
| Native vs hybrid vs mobile web? | Native built per platform; hybrid is web content in a native shell; mobile web runs in the phone browser. |
| What is Appium and how does it work? | Open-source tool using the WebDriver protocol; the server forwards commands to platform drivers (UiAutomator2, XCUITest). |
| Emulator vs simulator vs real device? | Android emulator mimics hardware; iOS simulator mimics software only; real devices find hardware/network/performance issues. |
| Which locator is best? | Accessibility ID (stable, cross-platform), then resource-id; avoid XPath. |
| What are capabilities? | Key-value settings telling Appium which platform, device and app to start. |
| How do you test deep links? | `adb shell am start -a android.intent.action.VIEW -d <url>` or `driver.get(url)`; check the right screen opens, also when logged out. |
| How do you get crash logs? | `adb logcat`, Android Studio Logcat, Firebase Crashlytics. |
| How do you test interruptions? | Calls/SMS on real devices or emulator console, background/foreground with `runAppInBackground`, network toggles with adb. |
| What security issues do you check in an APK? | Hard-coded secrets/keys, plain-text token storage, HTTP calls, exported activities, disabled certificate checks, sensitive data in logs. |
| What is an ANR? | "App Not Responding": the main thread blocked ~5 s; check logs and reproduce with slow network/large data. |
