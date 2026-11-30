Feature: Comprobantes de compra en Demoblaze

  @compra_web
  Scenario: Comprar el Galaxy S6 y el Sony Vaio
    Given que abro la tienda como invitado
    When agrego los productos "Samsung galaxy s6" y "Sony vaio i5" al carrito
    And voy al carrito
    Then debo ver los productos "Samsung galaxy s6" y "Sony vaio i5" en el carrito
    When compro 2 artículos por 1150 USD
    Then recibo el comprobante por 1150 USD

  @compra_android
  Scenario: Comprar el Galaxy S7 en Chrome para Android
    Given que abro la tienda como invitado
    When agrego el producto "Samsung galaxy s7" al carrito
    And voy al carrito
    Then debo ver el producto "Samsung galaxy s7" en el carrito
    When compro 1 artículos por 800 USD
    Then recibo el comprobante por 800 USD
