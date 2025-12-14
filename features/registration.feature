Feature: Registro de Nuevos Usuarios
  Como nuevo usuario de EchoVibe
  Quiero poder registrarme en la plataforma
  Para acceder a todas las funcionalidades

  @C_021
  Scenario: Registro de nuevo usuario con datos válidos
    Given estoy en la página de autenticación
    When intento registrar un usuario con username "nuevousuario" email "nuevo@echovibe.com" y password "P4ssw0rdN3w!"
    Then debo ver un mensaje de éxito en registro

@C_022
Scenario: Validación de campos obligatorios en registro
  Given estoy en la página de autenticación
  When intento registrar un usuario con username "" email "" y password ""
  Then debo ver un mensaje de error en registro
  And debo permanecer en la página de autenticación

  @C_027
  Scenario: Validación de formato de contraseña
    Given estoy en la página de autenticación
    When intento registrar un usuario con username "testuser" email "test@echovibe.com" y password "debil"
    Then debo ver un mensaje de error en registro
    And el mensaje debe indicar requisitos de contraseña