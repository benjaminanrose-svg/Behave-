Feature: Suite de Pruebas Automatizadas EchoVibe
  Como equipo de QA
  Queremos verificar las funcionalidades críticas (Auth, Player, Gestión)
  Para asegurar la calidad antes del despliegue

  # ==========================================
  # 1. PRUEBAS DE AUTENTICACIÓN
  # ==========================================

  Scenario Outline: Validación del Registro de Usuarios (C_021, C_022, C_023)
    Given navego a la página de "Autenticación"
    When despliego el formulario de registro
    And ingreso usuario "<user>", email "<email>" y contraseña "<pwd>"
    And hago clic en Registrarse
    Then debería ver el mensaje de registro "<mensaje>"

    Examples: Casos de Prueba
      | user      | email             | pwd    | mensaje                  |
      | NuevoUser | valido@test.com   | 123456 | Usuario creado con éxito |
      |           | vacio@test.com    | 123456 | Campos obligatorios      |
      | Admin     | admin@echovibe.com| 123456 | El usuario ya existe     |
      | UserBad   | email-invalido    | 123456 | Email inválido           |

  Scenario Outline: Inicio de Sesión (C_024, C_025)
    Given navego a la página de "Autenticación"
    When ingreso usuario "<user>" y contraseña "<pwd>" en login
    And hago clic en Ingresar
    Then debería ver el resultado de login "<resultado>"

    Examples: Casos de Prueba
      | user               | pwd      | resultado              |
      | admin@echovibe.com | admin123 | Redireccionando        |
      | usuario_fake       | 000000   | Credenciales inválidas |
      |                    |          | Campos requeridos      |

  # ==========================================
  # 2. PRUEBAS DE DASHBOARD Y REPRODUCTOR
  # ==========================================

  Scenario: Flujo Crítico de Reproducción (C_061, C_062, C_016)
    Given estoy logueado como administrador
    When hago clic en "Cargar Canciones"
    And hago clic en el botón Play de la primera canción
    Then el texto "Reproduciendo ahora" debería actualizarse
    And el botón principal debería cambiar a estado activo

  Scenario Outline: Búsqueda y Filtrado de Canciones (C_041, C_042)
    Given estoy logueado como administrador
    And hago clic en "Cargar Canciones"
    When escribo "<termino>" en el buscador
    Then la lista debería mostrar solo canciones que contengan "<termino>"

    Examples: Filtros
      | termino   |
      | Queen     |
      | Rock      |
      | Imagine   |

  # ==========================================
  # 3. GESTIÓN DE CONTENIDO (PLAYLISTS & HISTORIAL)
  # ==========================================

  Scenario Outline: Creación de Playlists (C_051, C_052)
    Given estoy logueado como administrador
    When ingreso el nombre de playlist "<nombre>"
    And confirmo la creación de la playlist
    Then debería ver un mensaje en playlist que contenga "<esperado>"

    Examples:
      | nombre             | esperado         |
      | Mis Favoritas 2024 | Playlist creada  |
      |                    | Nombre requerido |
      | Rock Clásico       | Playlist creada  |

  Scenario: Limpieza de Historial (C_087)
    Given estoy logueado como administrador
    When cargo el historial
    And presiono el botón de borrar historial
    And acepto la alerta del navegador
    Then la lista de historial debería estar vacía