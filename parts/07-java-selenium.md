# Part 7 – Java + Selenium Refresh (Weeks 9–10)

Goal: read, run and extend a Java/Selenium framework confidently. Many Indian job posts still ask for it. Your TypeScript knowledge transfers; the syntax is stricter.

## 7.1 Java vs TypeScript quick map

| TypeScript | Java |
|---|---|
| `const name: string = "x";` | `final String name = "x";` |
| `let n = 5;` | `int n = 5;` |
| `number` | `int`, `long`, `double` (primitives) / `Integer`, `Double` (objects) |
| `string[]` | `String[]` or `List<String>` |
| `{ [k: string]: number }` | `Map<String, Integer>` |
| `arr.map(x => x*2)` | `list.stream().map(x -> x * 2).toList()` |
| `console.log` | `System.out.println` |
| `===` | `==` for primitives, `.equals()` for objects/strings |
| `interface` | `interface` |
| `npm` + `package.json` | Maven + `pom.xml` |
| `try/catch` | `try/catch` + checked exceptions (`throws`) |

## 7.2 Java basics

```java
public class Basics {
    public static void main(String[] args) {
        int age = 30;
        double price = 29.99;
        boolean active = true;
        char grade = 'A';
        String name = "Asha";

        if (age >= 18) System.out.println(name + " is an adult");

        for (int i = 0; i < 3; i++) System.out.println("i=" + i);

        int[] nums = {5, 3, 8};
        for (int n : nums) System.out.println(n);

        String s = "  Hello World ";
        System.out.println(s.trim().toUpperCase().contains("HELLO"));
        System.out.println("a".equals("a"));   // compare strings with equals, not ==
    }
}
```

## 7.3 Collections

```java
import java.util.*;

List<String> browsers = new ArrayList<>(List.of("chrome", "firefox"));
browsers.add("edge");
browsers.remove("firefox");
System.out.println(browsers.size() + " " + browsers.get(0));

Set<String> unique = new HashSet<>(List.of("a", "b", "a"));   // [a, b] – no duplicates

Map<String, Integer> stock = new HashMap<>();
stock.put("Backpack", 5);
stock.put("Jacket", 0);
for (Map.Entry<String, Integer> e : stock.entrySet()) System.out.println(e.getKey() + "=" + e.getValue());
stock.getOrDefault("Hat", 0);
```

| Collection | Ordered? | Duplicates? | Use for |
|---|---|---|---|
| ArrayList | Yes (index) | Yes | Lists of items |
| LinkedList | Yes | Yes | Frequent insert/delete |
| HashSet | No | No | Unique values |
| LinkedHashSet | Insertion order | No | Unique, keep order |
| TreeSet | Sorted | No | Sorted unique values |
| HashMap | No | Unique keys | Key → value lookup |
| LinkedHashMap | Insertion order | Unique keys | Ordered map |

## 7.4 OOP in Java

```java
public abstract class BasePage {
    protected WebDriver driver;
    public BasePage(WebDriver driver) { this.driver = driver; }
    public abstract boolean isLoaded();               // abstraction
}

public class LoginPage extends BasePage {             // inheritance
    private final By username = By.id("user-name");    // encapsulation (private)
    public LoginPage(WebDriver driver) { super(driver); }
    @Override public boolean isLoaded() {             // polymorphism (overriding)
        return driver.findElement(username).isDisplayed();
    }
    public void login(String user, String pass) { /* ... */ }
    public void login(String user) { login(user, "secret_sauce"); }   // overloading
}
```

| Keyword | Meaning |
|---|---|
| `static` | Belongs to the class, not an object |
| `final` | Variable can't change / method can't be overridden / class can't be extended |
| `this` / `super` | Current object / parent class |
| `abstract` | Must be implemented by a child class |
| `interface` | Contract; a class can implement many |
| Overloading | Same name, different parameters (compile time) |
| Overriding | Child changes parent's method (run time) |

## 7.5 Exceptions and streams

```java
try {
    driver.findElement(By.id("missing")).click();
} catch (NoSuchElementException e) {
    System.out.println("Not found: " + e.getMessage());
} finally {
    System.out.println("cleanup");
}

// checked vs unchecked: IOException must be declared/caught; RuntimeException need not
List<Double> prices = List.of(29.99, 9.99, 15.99);
List<Double> sorted = prices.stream().sorted().toList();
double total = prices.stream().mapToDouble(Double::doubleValue).sum();
List<Double> cheap = prices.stream().filter(p -> p < 20).toList();
```

## 7.6 Practice: rewrite in Java

Rewrite problems 1–10 from Part 3.18 in Java (reverse string, palindrome, vowels, largest, duplicates, word count…). Interviewers often ask these in Java.

```java
// Reverse a string
public static String reverse(String s) {
    return new StringBuilder(s).reverse().toString();
}

// Count characters
public static Map<Character, Integer> charCount(String s) {
    Map<Character, Integer> m = new LinkedHashMap<>();
    for (char c : s.toCharArray()) m.put(c, m.getOrDefault(c, 0) + 1);
    return m;
}
```

## 7.7 Selenium WebDriver basics

```java
WebDriver driver = new ChromeDriver();       // Selenium Manager downloads the driver automatically
driver.manage().window().maximize();
driver.get("https://www.saucedemo.com/");
driver.findElement(By.id("user-name")).sendKeys("standard_user");
driver.findElement(By.id("password")).sendKeys("secret_sauce");
driver.findElement(By.id("login-button")).click();
System.out.println(driver.getCurrentUrl() + " | " + driver.getTitle());
driver.quit();    // quit() closes all windows and ends the session; close() closes the current window
```

## 7.8 Locators

| Locator | Example |
|---|---|
| id | `By.id("user-name")` |
| name | `By.name("q")` |
| className | `By.className("inventory_item")` |
| tagName | `By.tagName("a")` |
| linkText / partialLinkText | `By.linkText("Sign in")` |
| cssSelector | `By.cssSelector("button[data-test='login-button']")` |
| xpath | `By.xpath("//div[text()='Sauce Labs Backpack']/ancestor::div[@class='inventory_item']//button")` |

**XPath essentials:** `//tag[@attr='v']`, `//*[text()='x']`, `contains(@class,'btn')`, `starts-with(@id,'item')`, axes `parent::`, `ancestor::`, `following-sibling::`, `preceding-sibling::`, index `(//button)[2]`. Absolute XPath (`/html/body/div[2]`) is fragile; use relative.

**CSS essentials:** `#id`, `.class`, `tag[attr='v']`, `[attr*='part']`, `[attr^='start']`, `parent > child`, `ancestor descendant`, `li:nth-child(2)`.

## 7.9 Waits (most asked Selenium topic)

| Wait | How | Notes |
|---|---|---|
| Implicit | `driver.manage().timeouts().implicitlyWait(Duration.ofSeconds(10))` | Global for findElement; don't mix with explicit |
| Explicit | `new WebDriverWait(driver, Duration.ofSeconds(10)).until(ExpectedConditions.visibilityOfElementLocated(by))` | Waits for a specific condition – **preferred** |
| Fluent | `new FluentWait<>(driver).withTimeout(...).pollingEvery(...).ignoring(NoSuchElementException.class)` | Custom polling and ignored exceptions |
| `Thread.sleep` | fixed pause | Avoid |

Why not mix implicit + explicit: the waits can add up unpredictably (e.g. 10 s + 20 s), making failures slow and timing unreliable.

Common ExpectedConditions: `visibilityOfElementLocated`, `elementToBeClickable`, `presenceOfElementLocated`, `invisibilityOfElementLocated`, `textToBePresentInElementLocated`, `urlContains`, `alertIsPresent`, `frameToBeAvailableAndSwitchToIt`.

## 7.10 Common exceptions and fixes

| Exception | Cause | Fix |
|---|---|---|
| NoSuchElementException | Wrong locator or not loaded yet | Check locator; explicit wait |
| StaleElementReferenceException | Page re-rendered; old reference invalid | Find the element again; wait for refresh |
| TimeoutException | Condition never met | Check condition/locator; increase only if justified |
| ElementClickInterceptedException | Something covers it (overlay, toast) | Wait for overlay to disappear; scroll |
| ElementNotInteractableException | Hidden/disabled | Wait until visible/enabled |
| NoSuchFrameException / NoSuchWindowException | Wrong frame/window | Switch correctly |

## 7.11 Advanced interactions

```java
Actions actions = new Actions(driver);
actions.moveToElement(menu).perform();                // hover
actions.dragAndDrop(source, target).perform();
actions.contextClick(el).perform();                   // right click
actions.doubleClick(el).perform();

Select sort = new Select(driver.findElement(By.className("product_sort_container")));
sort.selectByValue("lohi");                           // also selectByVisibleText, selectByIndex

driver.switchTo().frame("mce_0_ifr");                  // iframe by name/id, index or WebElement
driver.switchTo().defaultContent();
Alert alert = driver.switchTo().alert(); alert.accept();   // dismiss(), getText(), sendKeys()

String parent = driver.getWindowHandle();
for (String h : driver.getWindowHandles()) if (!h.equals(parent)) driver.switchTo().window(h);

JavascriptExecutor js = (JavascriptExecutor) driver;
js.executeScript("arguments[0].scrollIntoView(true);", el);

File shot = ((TakesScreenshot) driver).getScreenshotAs(OutputType.FILE);
driver.findElement(By.id("file-upload")).sendKeys("C:/data/sample.txt");   // upload
```

## 7.12 Page Object Model with PageFactory (older style) and By (modern)

```java
public class LoginPage {
    private final WebDriver driver;
    private final WebDriverWait wait;
    private final By user = By.id("user-name"), pass = By.id("password"), btn = By.id("login-button");

    public LoginPage(WebDriver driver) {
        this.driver = driver;
        this.wait = new WebDriverWait(driver, Duration.ofSeconds(10));
    }
    public InventoryPage login(String u, String p) {
        wait.until(ExpectedConditions.visibilityOfElementLocated(user)).sendKeys(u);
        driver.findElement(pass).sendKeys(p);
        driver.findElement(btn).click();
        return new InventoryPage(driver);       // method chaining to the next page
    }
}
// PageFactory alternative: @FindBy(id = "user-name") WebElement user; + PageFactory.initElements(driver, this);
```

## 7.13 TestNG

```java
public class LoginTest {
    WebDriver driver;

    @BeforeMethod public void setUp() { driver = new ChromeDriver(); driver.get("https://www.saucedemo.com/"); }
    @AfterMethod  public void tearDown() { driver.quit(); }

    @DataProvider(name = "badLogins")
    public Object[][] badLogins() {
        return new Object[][] { {"standard_user", "wrong"}, {"locked_out_user", "secret_sauce"} };
    }

    @Test(dataProvider = "badLogins", groups = "regression")
    public void rejectsBadLogin(String u, String p) {
        new LoginPage(driver).login(u, p);
        Assert.assertTrue(driver.findElement(By.cssSelector("[data-test='error']")).isDisplayed());
    }

    @Test(priority = 1, groups = "smoke")
    public void validLogin() {
        new LoginPage(driver).login("standard_user", "secret_sauce");
        Assert.assertTrue(driver.getCurrentUrl().contains("inventory"));
    }
}
```

| TestNG feature | Purpose |
|---|---|
| `@BeforeSuite/@BeforeTest/@BeforeClass/@BeforeMethod` | Set-up at different levels (and matching @After…) |
| `@DataProvider` | Data-driven tests |
| `groups`, `priority`, `dependsOnMethods`, `enabled=false` | Organise tests |
| `testng.xml` | Suites, groups, parallel (`parallel="methods" thread-count="4"`), parameters |
| `Assert` vs `SoftAssert` | Hard assertion stops the test; soft collects failures (`assertAll()`) |
| Listeners (`ITestListener`) | Screenshot on failure, custom reporting |
| `IRetryAnalyzer` | Retry failed tests |

## 7.14 Cucumber (BDD)

```gherkin
Feature: Login
  Scenario Outline: Invalid login shows an error
    Given I am on the login page
    When I log in with "<user>" and "<pass>"
    Then I should see the error "<error>"
    Examples:
      | user            | pass         | error                 |
      | standard_user   | wrong        | do not match          |
      | locked_out_user | secret_sauce | locked out            |
```

```java
public class LoginSteps {
    @Given("I am on the login page") public void open() { DriverManager.get().get(BASE_URL); }
    @When("I log in with {string} and {string}") public void login(String u, String p) { new LoginPage(DriverManager.get()).login(u, p); }
    @Then("I should see the error {string}") public void error(String msg) { /* assert */ }
}
```

Terms: Feature, Scenario, Scenario Outline + Examples, Background (steps before each scenario), Given/When/Then/And, step definitions, hooks (`@Before`, `@After`), tags (`@smoke`), runner class with `@CucumberOptions`.

## 7.15 RestAssured (API testing in Java)

```java
given()
    .baseUri("https://restful-booker.herokuapp.com")
    .contentType("application/json")
    .body("{\"username\":\"admin\",\"password\":\"password123\"}")
.when()
    .post("/auth")
.then()
    .statusCode(200)
    .body("token", notNullValue());
```

## 7.16 Maven essentials

| Command | Does |
|---|---|
| `mvn clean test` | Clean and run tests |
| `mvn test -Dgroups=smoke` | TestNG group |
| `mvn test -Dcucumber.filter.tags="@smoke"` | Cucumber tags |
| `mvn test -Dbrowser=edge` | Pass a system property |

`pom.xml` holds dependencies (selenium-java, testng, cucumber, rest-assured) and plugins (surefire runs tests).

## 7.17 Selenium Grid in one paragraph

Grid runs tests on many browsers/machines in parallel. A hub receives sessions and routes them to nodes; tests use `RemoteWebDriver` with the grid URL. Cloud grids (BrowserStack, Sauce Labs, LambdaTest) offer hundreds of browser/OS combinations.

## 7.18 Phase 4 check

- [ ] Explain implicit vs explicit vs fluent wait and why not to mix them
- [ ] Explain and fix StaleElementReferenceException
- [ ] Write a TestNG test with a DataProvider from memory
- [ ] Walk through a Selenium framework: DriverManager, BasePage, a page, a step definition
- [ ] Answer "Playwright vs Selenium" in one minute
