package com.saucedemo.steps;

import com.saucedemo.utils.DriverFactory;
import io.cucumber.java.en.Then;
import io.cucumber.java.en.When;
import java.nio.file.Files;
import java.nio.file.Path;
import java.time.Duration;
import java.util.Map;
import org.openqa.selenium.*;
import org.openqa.selenium.support.ui.ExpectedConditions;
import org.openqa.selenium.support.ui.WebDriverWait;
import static org.junit.jupiter.api.Assertions.*;

public class CompraSteps {
    private static final By PURCHASE = By.xpath("//*[@id='orderModal']//button[normalize-space()='Purchase']");
    private static final By RECIBO = By.cssSelector(".sweet-alert");

    @When("compro {int} art\u00edculos por {int} USD")
    public void comprar(int cantidad, int importe) {
        WebDriver driver = DriverFactory.getDriver();
        var wait = new WebDriverWait(driver, Duration.ofSeconds(20));
        wait.until(ExpectedConditions.textToBe(By.id("totalp"), String.valueOf(importe)));
        assertEquals(cantidad, driver.findElements(By.cssSelector("#tbodyid tr")).size());
        driver.findElement(By.xpath("//button[normalize-space()='Place Order']")).click();
        wait.until(ExpectedConditions.visibilityOfElementLocated(By.id("name")));

        if (esAndroid(driver)) {
            completarCompraAndroid(driver, wait);
        } else {
            Map.of("name", "Cliente QA", "country", "Colombia", "city", "Bogota",
                   "card", "0000000000000000", "month", "12", "year", "2030")
                .forEach((campo, valor) -> driver.findElement(By.id(campo)).sendKeys(valor));
            driver.findElement(PURCHASE).click();
        }
    }

    private boolean esAndroid(WebDriver driver) {
        if (driver instanceof HasCapabilities capabilities) {
            Platform platform = capabilities.getCapabilities().getPlatformName();
            return platform != null && "ANDROID".equalsIgnoreCase(platform.name());
        }
        return false;
    }

    private void completarCompraAndroid(WebDriver driver, WebDriverWait wait) {
        JavascriptExecutor js = (JavascriptExecutor) driver;
        String[][] datos = {
            {"name", "Cliente QA"},
            {"country", "Colombia"},
            {"city", "Bogota"},
            {"card", "0000000000000000"},
            {"month", "12"},
            {"year", "2030"}
        };

        for (String[] dato : datos) {
            By locator = By.id(dato[0]);
            WebElement campo = wait.until(ExpectedConditions.elementToBeClickable(locator));
            js.executeScript("arguments[0].scrollIntoView({block: 'center', inline: 'nearest'});", campo);
            campo.clear();
            campo.sendKeys(dato[1]);
            wait.until(d -> dato[1].equals(d.findElement(locator).getDomProperty("value")));
        }

        js.executeScript("if (document.activeElement) { document.activeElement.blur(); }");
        for (String[] dato : datos) {
            assertEquals(dato[1], driver.findElement(By.id(dato[0])).getDomProperty("value"),
                    "Valor incorrecto en el formulario Android: " + dato[0]);
        }
        WebElement boton = wait.until(ExpectedConditions.elementToBeClickable(PURCHASE));
        js.executeScript("arguments[0].scrollIntoView({block: 'center', inline: 'nearest'});", boton);
        boton = wait.until(ExpectedConditions.elementToBeClickable(PURCHASE));
        // Un solo clic para evitar repetir una compra que pudo haberse procesado.
        js.executeScript("arguments[0].click();", boton);
        System.out.println("Android: formulario validado y clic en Purchase ejecutado.");
    }

    @Then("recibo el comprobante por {int} USD")
    public void validarRecibo(int importe) throws Exception {
        WebDriver driver = DriverFactory.getDriver();
        var wait = new WebDriverWait(driver, Duration.ofSeconds(esAndroid(driver) ? 45 : 20));
        wait.until(ExpectedConditions.textToBe(By.cssSelector(".sweet-alert h2"), "Thank you for your purchase!"));
        var recibo = driver.findElement(RECIBO);
        var ruta = Path.of("build", "evidences", "recibo.png");
        Files.createDirectories(ruta.getParent());
        Files.write(ruta, recibo.getScreenshotAs(OutputType.BYTES));
        var lineas = recibo.findElement(By.tagName("p")).getText().lines().map(String::trim).toList();
        assertTrue(lineas.stream().anyMatch(linea -> linea.matches("Id: [0-9]+")), "Falta el ID");
        assertTrue(lineas.contains("Amount: " + importe + " USD"), "Importe incorrecto");
        assertTrue(lineas.contains("Name: Cliente QA"), "Nombre incorrecto");
    }
}
