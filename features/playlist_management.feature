Feature: Gestión de Playlists
  Como usuario de EchoVibe
  Quiero crear y gestionar mis playlists
  Para organizar mi música favorita

  @C_051
  Scenario: Crear nueva playlist vacía
    Given estoy logueado como usuario normal
    When navego a la sección de playlists
    And creo una nueva playlist llamada "Mis Favoritas"
    Then debo ver la playlist "Mis Favoritas" en mi lista
    And la playlist debe estar vacía

  @C_052
  Scenario: Validación de nombre duplicado de playlist
    Given estoy logueado como usuario normal
    And tengo una playlist existente llamada "Rock Clásico"
    When intento crear otra playlist llamada "Rock Clásico"
    Then debo ver un mensaje de error de nombre duplicado

  @C_053
  Scenario: Agregar canción a una playlist existente
    Given estoy logueado como usuario normal
    And tengo una playlist "Viaje en Auto"
    And existe la canción "Highway to Hell" en el catálogo
    When agrego la canción "Highway to Hell" a la playlist "Viaje en Auto"
    Then la playlist "Viaje en Auto" debe contener la canción

  @C_055
  Scenario: Eliminar canción de una playlist
    Given estoy logueado como usuario normal
    And tengo la playlist "Ejercicio" que contiene la canción "Eye of the Tiger"
    When elimino la canción "Eye of the Tiger" de la playlist "Ejercicio"
    Then la playlist "Ejercicio" no debe contener "Eye of the Tiger"

  @C_056
  Scenario: Renombrar playlist
    Given estoy logueado como usuario normal
    And tengo una playlist llamada "Viejitas"
    When cambio el nombre de la playlist a "Clásicos Atemporales"
    Then debo ver la playlist con el nuevo nombre "Clásicos Atemporales"
    And el nombre anterior "Viejitas" no debe existir

  @C_060
  Scenario: Seguridad - Intentar borrar playlist de otro usuario
    Given estoy logueado como usuario normal
    And existe una playlist de otro usuario "Lista Privada"
    When intento eliminar la playlist "Lista Privada"
    Then debo ver un mensaje de error de permisos
    And la playlist no debe ser eliminada