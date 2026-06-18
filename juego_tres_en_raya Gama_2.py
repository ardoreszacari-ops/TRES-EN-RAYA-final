import tkinter as tk
from tkinter import messagebox, simpledialog
from PIL import Image, ImageTk
import random

 
# VENTANA PRINCIPAL
ventana = tk.Tk()
ventana.title("Tres en Raya Educativo")

# DISMINUIDO:  500x740 para que quepa en cualquier pantalla
ventana.geometry("500x740")
ventana.resizable(False, False)          
ventana.config(bg="#F5F5F5")

# LOGO UNIFRANZ 
imagen_logo = Image.open("foto.webp")

# tamaño del logo
imagen_logo = imagen_logo.resize((144, 74))

logo_tk = ImageTk.PhotoImage(imagen_logo)

label_logo = tk.Label(
    ventana,
    image=logo_tk,
    bg="#F5F5F5",
    borderwidth=0
)

# Esquina superior derecha
label_logo.place(relx=0.5, rely=1.0, x=0, y=-10, anchor="s")
 
# VARIABLES
jugador_actual = "X"    
tablero = [""] * 9
botones = []

# Emojis
simbolo_x = "🔥"
simbolo_o = "❄"

# Puntuaciones
puntos_x = 0
puntos_o = 0

# Colores
color_fondo   = "#F5F5F5"
color_tablero = "#F5F5F5"
color_boton   = "#4C9D86"
color_texto   = "white"

 
# MODO DE JUEGO  (1=2 jugadores, 2=vs Robot) 
modo_juego = tk.IntVar(value=1)   

 
# TIMER 
TIEMPO_MAX     = 15
tiempo_actual  = TIEMPO_MAX
timer_id       = None
juego_activo   = False   

 
# PREGUNTAS
preguntas = [
    {"pregunta": "¿Qué palabra clave se utiliza para definir una función?", "respuesta": "def"},
    {"pregunta": "¿Tipo de dato decimal?", "respuesta": "float"},
    {"pregunta": "¿Palabra clave para una condición?", "respuesta": "if"},
    {"pregunta": "¿Tipo de dato entero?", "respuesta": "int"},
    {"pregunta": "¿Función para ingresar datos?", "respuesta": "input"},
    {"pregunta": "¿Conjunto de instrucciones?", "respuesta": "algoritmo"},
    {"pregunta": "¿Función para mostrar datos?", "respuesta": "print"},
    {"pregunta": "¿Operador de módulo?", "respuesta": "%"},
    {"pregunta": "¿Error en un programa?", "respuesta": "bug"}
]

 
# FUNCIONES
def verificar_ganador():
    combinaciones = [
        [0,1,2],[3,4,5],[6,7,8],
        [0,3,6],[1,4,7],[2,5,8],
        [0,4,8],[2,4,6]
    ]
    for combo in combinaciones:
        a, b, c = combo
        if tablero[a] == tablero[b] == tablero[c] != "":
            for i in combo:
                botones[i].config(bg="#00c853")
            return True
    return False

def verificar_empate():
    return "" not in tablero

def cambiar_jugador():
    global jugador_actual
    if jugador_actual == "X":
        jugador_actual = "O"
        turno = simbolo_o
    else:
        jugador_actual = "X"
        turno = simbolo_x
    etiqueta_turno.config(text=f"Turno: {turno}")

def iniciar_timer():
    global tiempo_actual, timer_id
    if timer_id:
        ventana.after_cancel(timer_id)
    tiempo_actual = TIEMPO_MAX
    actualizar_barra()
    tick()

def tick():
    global tiempo_actual, timer_id
    if not juego_activo:
        return
    tiempo_actual -= 1
    actualizar_barra()

    if tiempo_actual <= 0:
        messagebox.showwarning(
            "⏰ ¡Tiempo!",
            f"¡Se acabó el tiempo!\n{etiqueta_turno.cget('text')} pierde su turno."
        )
        cambiar_jugador()
        iniciar_timer()
        return
    timer_id = ventana.after(1000, tick)

def detener_timer():
    global timer_id
    if timer_id:
        ventana.after_cancel(timer_id)
        timer_id = None

def actualizar_barra():
    canvas_timer.delete("all")
    ancho_total = 440  # REDUCIDO para el nuevo ancho de ventana
    ratio = tiempo_actual / TIEMPO_MAX
    ancho_fill = int(ancho_total * ratio)

    canvas_timer.create_rectangle(0, 0, ancho_total, 18, fill="#2c2c3e", outline="")

    if ratio > 0.5:
        color = "#0fad5e"
    elif ratio > 0.25:
        color = "#ffd740"
    else:
        color = "#ff5252"

    if ancho_fill > 0:
        canvas_timer.create_rectangle(0, 0, ancho_fill, 18, fill=color, outline="")

    canvas_timer.create_text(
        ancho_total // 2, 9,
        text=f"⏱ {tiempo_actual}s",
        fill="white", font=("Arial", 9, "bold")
    )

def hacer_pregunta():
    pregunta = random.choice(preguntas)
    respuesta_usuario = simpledialog.askstring(
        "❓ Pregunta",
        pregunta["pregunta"] + "\n\n(Tienes que responder para marcar la casilla)"
    )
    if respuesta_usuario is None:
        return False
    respuesta_usuario = respuesta_usuario.lower().strip()
    if respuesta_usuario == pregunta["respuesta"]:
        messagebox.showinfo("✅ Correcto", "¡Respuesta correcta! 🎉")
        return True
    else:
        messagebox.showerror(
            "❌ Incorrecto",
            f"Respuesta incorrecta.\nLa respuesta era: {pregunta['respuesta']}\nPierdes el turno."
        )
        return False

def turno_robot():
    pos = buscar_jugada("O")
    if pos is not None:
        colocar_ficha(pos, "O")
        return
    pos = buscar_jugada("X")
    if pos is not None:
        colocar_ficha(pos, "O")
        return
    if tablero[4] == "":
        colocar_ficha(4, "O")
        return
    for esquina in [0, 2, 6, 8]:
        if tablero[esquina] == "":
            colocar_ficha(esquina, "O")
            return
    libres = [i for i, v in enumerate(tablero) if v == ""]
    if libres:
        colocar_ficha(random.choice(libres), "O")

def buscar_jugada(jugador):
    combos = [
        [0,1,2],[3,4,5],[6,7,8],
        [0,3,6],[1,4,7],[2,5,8],
        [0,4,8],[2,4,6]
    ]
    for combo in combos:
        vals = [tablero[i] for i in combo]
        if vals.count(jugador) == 2 and vals.count("") == 1:
            return combo[vals.index("")]
    return None

def colocar_ficha(posicion, jugador):
    global puntos_x, puntos_o
    tablero[posicion] = jugador

    if jugador == "X":
        botones[posicion].config(text=simbolo_x, fg="#ff5252")
    else:
        botones[posicion].config(text=simbolo_o, fg="#40c4ff")

    if verificar_ganador():
        detener_timer()
        if jugador == "X":
            puntos_x += 1
            ganador = simbolo_x
        else:
            puntos_o += 1
            ganador = simbolo_o
        etiqueta_puntos.config(text=f"🔥 {puntos_x}  VS  {puntos_o} ❄")
        msg = f"¡El jugador {ganador} ganó! 🏆" if jugador == "X" else "¡El Robot ganó! 🤖"
        messagebox.showinfo("🏆 Ganador", msg)
        desactivar_botones()
        return

    if verificar_empate():
        detener_timer()
        messagebox.showinfo("🤝 Empate", "¡Empate! Bien jugado.")
        return

def clic(posicion):
    global jugador_actual, puntos_x, puntos_o
    if not juego_activo:
        messagebox.showwarning("⚠️", "Elige un modo de juego primero.")
        return

    if tablero[posicion] == "":
        detener_timer()   
        correcta = hacer_pregunta()
        if correcta:
            colocar_ficha(posicion, jugador_actual)
            if juego_activo and "" in tablero and not verificar_ganador():
                cambiar_jugador()
                if modo_juego.get() == 2 and jugador_actual == "O":
                    ventana.after(600, lambda: [turno_robot(), cambiar_jugador(), iniciar_timer()])
                    return
            iniciar_timer()
        else:
            cambiar_jugador()
            iniciar_timer()

def desactivar_botones():
    global juego_activo
    juego_activo = False
    for boton in botones:
        boton.config(state="disabled")

def reiniciar_juego():
    global tablero, jugador_actual, juego_activo
    detener_timer()
    tablero = [""] * 9
    jugador_actual = "X"
    juego_activo = True
    etiqueta_turno.config(text=f"Turno: {simbolo_x}")
    for boton in botones:
        boton.config(text="", state="normal", bg=color_boton)
    iniciar_timer()

def reiniciar_puntos():
    global puntos_x, puntos_o
    puntos_x = 0
    puntos_o = 0
    etiqueta_puntos.config(text="🔥 0  VS  0 ❄")

def seleccionar_modo():
    reiniciar_juego()
    m = modo_juego.get()
    if m == 1:
        subtitulo.config(text="🔥 VS ❄  |  2 Jugadores")
    else:
        subtitulo.config(text="🔥 VS 🤖  |  vs Robot")
    etiqueta_turno.config(text=f"Turno: {simbolo_x}")

 
# DISEÑO DE INTERFAZ (AJUSTADO)
titulo = tk.Label(
    ventana, text="TRES EN RAYA EDUCATIVO",
    font=("Bauhaus 93", 23, "bold"), bg=color_fondo, fg="#DAA30C" # REDUCIDO font de 24 a 20
)
titulo.pack(pady=(10, 0))

frame_modo = tk.Frame(ventana, bg=color_fondo)
frame_modo.pack(pady=4) # REDUCIDO de 6 a 4

tk.Label(frame_modo, text="Modo:", font=("Arial", 11, "bold"),
         bg=color_fondo, fg="#005F73").pack(side="left", padx=6)

tk.Radiobutton(
    frame_modo, text="👥 2 Jugadores", variable=modo_juego, value=1,
    font=("Arial", 11), bg=color_fondo, fg="#5c12e6",
    selectcolor="#2c2c3e", activebackground=color_fondo, command=seleccionar_modo
).pack(side="left", padx=6)

tk.Radiobutton(
    frame_modo, text="🤖 vs Robot", variable=modo_juego, value=2,
    font=("Arial", 11), bg=color_fondo, fg="#ff5252",
    selectcolor="#2c2c3e", activebackground=color_fondo, command=seleccionar_modo
).pack(side="left", padx=6)

subtitulo = tk.Label(
    ventana, text="🔥 VS ❄  |  2 Jugadores",
    font=("Arial", 14), bg=color_fondo, fg="black" # REDUCIDO font de 18 a 14
)
subtitulo.pack(pady=2)

canvas_timer = tk.Canvas(
    ventana, width=440, height=18, # REDUCIDO ancho de 580 a 440
    bg=color_fondo, highlightthickness=0
)
canvas_timer.pack(pady=4)
actualizar_barra()   

etiqueta_turno = tk.Label(
    ventana, text=f"Turno: {simbolo_x}",
    font=("Arial", 14, "bold"), bg=color_fondo, fg="#F2784B" # REDUCIDO font de 17 a 14
)
etiqueta_turno.pack(pady=2)

etiqueta_puntos = tk.Label(
    ventana, text="🔥 0  VS  0 ❄",
    font=("Arial", 16, "bold"), bg=color_fondo, fg="#215c4d" # REDUCIDO font de 20 a 16
)
etiqueta_puntos.pack(pady=4)

 
# TABLERO AJUSTADO
frame_tablero = tk.Frame(ventana, bg=color_tablero)
frame_tablero.pack(pady=6)

for i in range(9):
    boton = tk.Button(
        frame_tablero,
        text="",
        font=("Arial", 26),  # REDUCIDO: Tamaño de la fuente de 36 a 26
        width=4,             # Mantener proporción horizontal
        height=2,            # Mantener proporción vertical
        bg=color_boton,
        fg=color_texto,
        activebackground="#5c6bc0",
        relief="raised",
        bd=4,                # REDUCIDO: Borde ligeramente más delgado
        command=lambda i=i: clic(i)
    )
    # REDUCIDO: Padding entre botones de 8 a 4 para compactar el tablero
    boton.grid(row=i//3, column=i%3, padx=4, pady=4)
    botones.append(boton)

 
# BOTONES DE ACCIÓN
frame_botones = tk.Frame(ventana, bg=color_fondo)
frame_botones.pack(pady=10)

btn_reiniciar = tk.Button(
    frame_botones, text="🔄 Reiniciar Juego",
    font=("Arial", 11, "bold"), bg="#ff9800", fg="white", # REDUCIDO font de 14 a 11
    padx=10, pady=6, command=reiniciar_juego
)
btn_reiniciar.grid(row=0, column=0, padx=8)

btn_reset_puntos = tk.Button(
    frame_botones, text="🏆 Reiniciar Puntos",
    font=("Arial", 11, "bold"), bg="#e53935", fg="white", # REDUCIDO font de 14 a 11
    padx=10, pady=6, command=reiniciar_puntos
)
btn_reset_puntos.grid(row=0, column=1, padx=8)

ventana.mainloop()