Feature: Administración del Catálogo de Canciones
  Como administrador de EchoVibe
  Quiero gestionar el catálogo de canciones
  Para mantener actualizado el contenido musical

  @C_011
  Scenario: Crear nueva canción con metadata completa
    Given estoy logueado como administrador
    And navego a la sección de administración
    When creo una nueva canción con título "Nueva Canción"
    And agrego artista "Artista Principal"
    And agrego género "Rock"
    And subo archivo de audio "cancion_valida.mp3"
    And guardo la canción
    Then debo ver la canción en el listado del catálogo
    And debo ver un mensaje de éxito

  @C_012
  Scenario: Validación al crear canción sin título o archivo
    Given estoy logueado como administrador
    And navego a la sección de administración
    When intento crear una canción sin título
    And guardo la canción
    Then debo ver un mensaje de error de campos obligatorios

  @C_013
  Scenario: Editar título o artista de una canción existente
    Given estoy logueado como administrador
    And navego a la sección de administración
    And existe una canción "Canción Existente"
    When edito la canción "Canción Existente"
    And cambio el título a "Canción Modificada"
    And guardo los cambios
    Then debo ver el nuevo título en el listado

  @C_014
  Scenario: Eliminar una canción del catálogo
    Given estoy logueado como administrador
    And navego a la sección de administración
    And existe una canción "Canción a Eliminar"
    When elimino la canción "Canción a Eliminar"
    And confirmo la eliminación
    Then la canción no debe aparecer en el listado
    And debo ver un mensaje de eliminación exitosa

  @C_016
  Scenario: Carga correcta del listado de canciones
    Given estoy logueado como usuario normal
    When navego al catálogo de canciones
    Then debo ver una lista de canciones
    And debo ver controles de paginación
    And cada canción debe mostrar título y artista

  @C_017
  Scenario: Validación de seguridad - Usuario normal no ve botones de editar/borrar
    Given estoy logueado como usuario normal
    When navego al catálogo de canciones
    Then no debo ver botones de editar canciones
    And no debo ver botones de eliminar canciones

  @C_020
  Scenario: Verificación de integridad del archivo de audio subido
    Given estoy logueado como administrador
    And navego a la sección de administración
    When subo un archivo de audio corrupto "audio_corrupto.mp3"
    Then debo ver un mensaje de error de archivo inválido
    