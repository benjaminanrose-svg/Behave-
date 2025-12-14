Feature: Búsqueda y Descubrimiento de Contenido
  Como usuario de EchoVibe
  Quiero buscar canciones y contenido
  Para encontrar rápidamente lo que me interesa

  @C_041
  Scenario: Búsqueda exacta por nombre de canción
    Given estoy logueado como usuario normal
    And existe la canción "Imagine" en el catálogo
    When ingreso "Imagine" en el campo de búsqueda
    And presiono Enter
    Then debo ver la canción "Imagine" en los resultados
    And no debo ver otras canciones

  @C_042
  Scenario: Búsqueda parcial (autocompletado/filtro)
    Given estoy logueado como usuario normal
    And existen canciones que contienen "Love" en el título
    When ingreso "Lov" en el campo de búsqueda
    Then debo ver sugerencias de autocompletado
    And las sugerencias deben contener "Love"

  @C_048
  Scenario: Mensaje de feedback "No se encontraron resultados"
    Given estoy logueado como usuario normal
    When ingreso "TerminoInexistenteXYZ" en el campo de búsqueda
    And presiono Enter
    Then debo ver el mensaje "No se encontraron resultados"
    And no debo ver ninguna canción en los resultados

  @C_049
  Scenario: Tiempo de respuesta de la búsqueda (< 2 segundos)
    Given estoy logueado como usuario normal
    When ingreso "Rock" en el campo de búsqueda
    And presiono Enter
    Then los resultados deben cargarse en menos de 2 segundos

  @C_050
  Scenario: Limpiar búsqueda restaura la lista completa
    Given estoy logueado como usuario normal
    And he realizado una búsqueda de "Pop"
    And veo resultados filtrados
    When limpio la búsqueda
    Then debo ver la lista completa de canciones
    And el campo de búsqueda debe estar vacío