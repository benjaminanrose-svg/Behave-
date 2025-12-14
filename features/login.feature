Feature: Autenticación de Usuarios
  Como usuario de EchoVibe
  Quiero poder autenticarme en el sistema
  Para acceder a mis funcionalidades personalizadas

  @registro_login
  Scenario: Registro y login con nuevo usuario
    Given estoy en la página de autenticación
    When intento registrar un usuario con username "nuevoUsuario" email "nuevo@test.com" y password "password123"
    Then debo ver un mensaje de éxito en registro
    When ingreso las credenciales del usuario registrado
    And hago clic en el botón login
    Then debo ser redirigido al dashboard
    And el botón de logout debe ser visible

  @C_024
  Scenario: Login exitoso con credenciales correctas
    Given tengo un usuario normal registrado
    And estoy en la página de autenticación
    When intento hacer login con credenciales correctas
    Then debo ser redirigido al dashboard
    And debo ver un mensaje de éxito en login
    And el botón de logout debe ser visible

  @C_025
  Scenario: Login fallido con credenciales incorrectas
    Given estoy en la página de autenticación
    When intento hacer login con email "usuario@inexistente.com" y password "password_incorrecta"
    Then debo permanecer en la página de autenticación
    And debo ver un mensaje de error en login
    And el botón de logout no debe ser visible

  @C_028
  Scenario: Persistencia de sesión tras recargar navegador
    Given tengo un usuario normal registrado
    And estoy en la página de autenticación
    When intento hacer login con credenciales correctas
    And recargo la página
    Then debo permanecer en el dashboard
    And el botón de logout debe ser visible

  @C_030
  Scenario: Logout exitoso e invalidación de sesión
    Given tengo un usuario normal registrado
    And estoy en la página de autenticación
    And intento hacer login con credenciales correctas
    When hago logout
    Then debo ser redirigido a la página de autenticación
    And el botón de logout no debe ser visible