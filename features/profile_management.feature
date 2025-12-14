Feature: Gestión de Perfil de Usuario
  Como usuario registrado
  Quiero gestionar mi perfil personal
  Para personalizar mi experiencia en EchoVibe

  @C_031
  Scenario: Modificar nombre y apellidos del usuario
    Given estoy logueado como usuario normal
    And navego a la página de perfil
    When modifico el nombre a "Juan Carlos"
    And modifico los apellidos a "Pérez González"
    And guardo los cambios del perfil
    Then debo ver un mensaje de confirmación
    And los cambios deben persistir al recargar la página

  @C_032
  Scenario: Subir imagen de avatar (JPG/PNG)
    Given estoy logueado como usuario normal
    And navego a la página de perfil
    When subo una imagen de avatar "avatar_valido.jpg"
    Then debo ver la imagen de avatar actualizada
    And debo ver un mensaje de éxito

  @C_033
  Scenario: Validación de formato de archivo de avatar (rechazar PDF/EXE)
    Given estoy logueado como usuario normal
    And navego a la página de perfil
    When intento subir un archivo "documento.pdf" como avatar
    Then debo ver un mensaje de error de formato inválido
    And la imagen de avatar no debe cambiar

  @C_035
  Scenario: Validación de campos obligatorios en perfil
    Given estoy logueado como usuario normal
    And navego a la página de perfil
    When limpio el campo de nombre
    And guardo los cambios del perfil
    Then debo ver un mensaje de error de campo obligatorio

  @C_037
  Scenario: Persistencia de cambios del perfil tras relogueo
    Given estoy logueado como usuario normal
    And navego a la página de perfil
    When modifico el nombre a "Usuario Modificado"
    And guardo los cambios del perfil
    And hago logout
    And vuelvo a hacer login
    And navego a la página de perfil
    Then el nombre debe ser "Usuario Modificado"

  @C_039
  Scenario: Visualización correcta del avatar en el header
    Given estoy logueado como usuario normal
    And tengo un avatar configurado
    Then debo ver mi avatar en el header de la aplicación

  @C_040
  Scenario: Campo email debe ser de solo lectura (no editable)
    Given estoy logueado como usuario normal
    And navego a la página de perfil
    Then el campo email debe estar deshabilitado para edición