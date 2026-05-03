# Documentación del Sistema: Control de Flota de Vehículos

Este documento proporciona una explicación general del programa, un resumen de las fases del proyecto, y detalla en qué partes del código se evidencian los 4 pilares de la Programación Orientada a Objetos (POO). Además, incluye una guía directa para facilitar la creación de los diagramas UML.

---

## 1. Explicación General del Programa

El sistema **Control de Flota** es una aplicación de consola desarrollada en Python que permite a una empresa gestionar sus vehículos (Automóviles, Camiones, Buses, Motocicletas) y a sus conductores. 

**Funcionalidades Principales:**
- **Gestión de Vehículos:** Registro de vehículos con características específicas según su tipo (ej. un camión tiene capacidad de carga).
- **Gestión de Conductores:** Registro de conductores con su información personal (cédula, nombre, licencia).
- **Asignación:** Vincula un conductor a un vehículo específico.
- **Mantenimientos:** Registra el mantenimiento de cada vehículo y calcula automáticamente el costo según el tipo de vehículo.
- **Reportes:** Genera informes detallados de la flota.
- **Persistencia de Datos:** Guarda y carga automáticamente la información desde un archivo JSON (`datos/flota.json`).

---

## 2. Fases del Proyecto (Resumen para la Documentación)

Para estructurar el informe final, el ciclo de vida de este proyecto se dividió en las siguientes 4 fases:

1. **Análisis:** Se levantaron los requerimientos del sistema. Se identificó la necesidad de gestionar diferentes tipos de vehículos y conductores, además de requerir que la información no se perdiera al cerrar el programa (persistencia).
2. **Diseño:** Se estructuró la arquitectura del software basándose en el paradigma Orientado a Objetos. Se definieron las clases principales (`Vehiculo`, `Conductor`), las relaciones entre ellas y se decidió usar un archivo `.json` como base de datos ligera.
3. **Desarrollo:** Se programó el sistema en Python, aplicando los 4 pilares de la POO. Se dividió el código en módulos (`modelos/`, `servicios/`) para mantenerlo limpio, escalable y ordenado.
4. **Pruebas:** Se ejecutaron pruebas manuales (utilizando el menú interactivo y el archivo `test_flota.py`) para asegurar que la asignación de conductores, el cálculo polimórfico de mantenimientos y el guardado de datos funcionaran sin errores.

---

## 3. Los 4 Pilares de la POO en el Código

### Pilar 1: Abstracción
- **¿Dónde se encuentra?** En el archivo `modelos/vehiculo.py`.
- **¿Cómo se aplica?** Se define la clase base `Vehiculo` utilizando el módulo `abc` de Python. Es una clase abstracta que no se puede instanciar, sirviendo como molde. Obliga a sus clases hijas a implementar métodos como `calcular_costo_mantenimiento()`.

### Pilar 2: Encapsulamiento
- **¿Dónde se encuentra?** En todas las clases (`vehiculo.py`, `camion.py`, `conductor.py`, etc.).
- **¿Cómo se aplica?** Todos los atributos son **privados** (usan doble guion bajo, ej. `self.__placa`). Para acceder o modificarlos desde afuera, se utilizan exclusivamente métodos **Getters** (ej. `get_placa()`) y **Setters** (ej. `set_kilometraje()`), los cuales incluyen validaciones de seguridad.

### Pilar 3: Herencia
- **¿Dónde se encuentra?** En los archivos de vehículos específicos: `camion.py`, `automovil.py`, `bus.py`, y `motocicleta.py`.
- **¿Cómo se aplica?** Estas clases **heredan** de la clase padre `Vehiculo` (`class Camion(Vehiculo):`). Reutilizan atributos base (placa, marca) e incorporan los propios de su tipo (el camión añade `capacidad_carga_tons`).

### Pilar 4: Polimorfismo
- **¿Dónde se encuentra?** En las implementaciones de los métodos abstractos dentro de las clases hijas.
- **¿Cómo se aplica?** Cada vehículo responde diferente al mismo método. Al llamar a `calcular_costo_mantenimiento()`, un `Camion` lo calcula en base a sus toneladas de carga, mientras que una `Motocicleta` lo hace según su cilindraje.

---

## 4. Guía Paso a Paso para Construir el Diagrama de Clases (UML)

*(Nota para el encargado de los diagramas: Sigue estas instrucciones para que el UML coincida perfectamente con el código).*

1. **La Clase Padre (Abstracta):**
   - Dibuja una caja central llamada `Vehiculo`.
   - Como es abstracta, el nombre `Vehiculo` debe ir en **letra cursiva**.
   - Los métodos `calcular_costo_mantenimiento()` y `generar_reporte()` también ponlos en **cursiva**.

2. **Visibilidad (Encapsulamiento):**
   - **Atributos:** TODOS los atributos (placa, marca, modelo, kilometraje, etc.) deben llevar un símbolo menos (`-`) al inicio, indicando que son *Private*.
   - **Métodos:** Todos los métodos, incluyendo los *Getters* y *Setters*, deben llevar un símbolo más (`+`) al inicio, indicando que son *Public*.

3. **Herencia (Las clases hijas):**
   - Dibuja 4 cajas debajo de `Vehiculo`: `Automovil`, `Bus`, `Camion` y `Motocicleta`.
   - Dibuja una línea sólida desde cada una de estas 4 cajas hacia `Vehiculo`. La línea debe terminar en una **flecha con un triángulo blanco/vacío** apuntando hacia `Vehiculo` (símbolo de Herencia/Generalización).

4. **Clase Conductor y Asociación:**
   - Dibuja una caja independiente llamada `Conductor` (con sus atributos privados y métodos públicos).
   - Traza una línea simple que conecte `Conductor` con `Vehiculo`. Esto representa una **Asociación**, ya que un vehículo puede tener asignado un conductor.

5. **Clase Flota (Controlador):**
   - Opcionalmente, puedes dibujar una clase `Flota` (en el paquete `servicios`). Esta clase tiene una relación de **Agregación** (rombo vacío) hacia `Vehiculo` y `Conductor`, porque la Flota "contiene" listas de esos objetos.

---

## 5. Estructura de Directorios

- `main.py`: Punto de entrada del programa.
- `menu.py`: Maneja la interfaz gráfica de consola.
- `modelos/`: Contiene las clases del dominio (`Vehiculo`, `Conductor` y las clases hijas).
- `servicios/`: Contiene la lógica principal (`flota.py` y `reportes.py`).
- `datos/`: Carpeta donde se guarda la base de datos `flota.json`.

