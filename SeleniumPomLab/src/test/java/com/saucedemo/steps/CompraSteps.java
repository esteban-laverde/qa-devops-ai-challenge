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
    @When("compro {int} artículos por {int} USD")
    public void comprar(int cantidad, int importe) {
        WebDriver driver = DriverFactory.getDriver();
        var wait = new WebDriverWait(driver, Duration.ofSeconds(20));
        wait.until(ExpectedConditions.textToBe(By.id("totalp"), String.valueOf(importe)));
        assertEquals(cantidad, driver.findElements(By.cssSelector("#tbodyid tr")).size());
        driver.findElement(By.xpath("//button[normalize-space()='Place Order']")).click();
        wait.until(ExpectedConditions.visibilityOfElementLocated(By.id("name")));
        Map.of("name", "Cliente QA", "country", "Colombia", "city", "Bogota",
               "card", "0000000000000000", "month", "12", "year", "2030")
            .forEach((campo, valor) -> driver.findElement(By.id(campo)).sendKeys(valor));
        driver.findElement(By.xpath("//*[@id='orderModal']//button[normalize-space()='Purchase']")).click();
    }

    @Then("recibo el comprobante por {int} USD")
    public void validarRecibo(int importe) throws Exception {
        WebDriver driver = DriverFactory.getDriver();
        var wait = new WebDriverWait(driver, Duration.ofSeconds(20));
        wait.until(ExpectedConditions.textToBe(By.cssSelector(".sweet-alert h2"), "Thank you for your purchase!"));
        var recibo = driver.findElement(By.cssSelector(".sweet-alert"));
        var ruta = Path.of("build", "evidences", "recibo.png");
        Files.createDirectories(ruta.getParent());
        Files.write(ruta, recibo.getScreenshotAs(OutputType.BYTES));
        var lineas = recibo.findElement(By.tagName("p")).getText().lines().map(String::trim).toList();
        assertTrue(lineas.stream().anyMatch(linea -> linea.matches("Id: [0-9]+")), "Falta el ID");
        assertTrue(lineas.contains("Amount: " + importe + " USD"), "Importe incorrecto");
        assertTrue(lineas.contains("Name: Cliente QA"), "Nombre incorrecto");
    }
}
