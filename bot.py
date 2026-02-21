from flask import Flask, request
import requests
import time

app = Flask(__name__)

# ===============================
# CONFIGURACIÓN WHATSAPP
# ===============================
VERIFY_TOKEN = "lotesbot"
WHATSAPP_TOKEN = "EAATz5zZBFCUEBQzKuiV2fQGFHPZCNaVlth6FigFUyCgUKDpgvZCcm7TgrZBZCKHMRqCe1PQqKXBgg8T33fo1a36h09NwRwzMaltdZASPGajJhkOssHaPe2KOAM5ZAuFZBLXcr25yDEaiZCupsCcrs5wTtJE0KbjwnExONA7wTf6tu6bxYqXGJm2qNX1LMgY0N5nqGlbCMsg0mZCDGb2mZBDI4CeZAxRbZBvtJc3OaZBXmWvm5pOLyDEBijYu3xDx4u5qjYp7vgiFLqXTtYKabbyJy9KValEMfCLgZDZD"
PHONE_NUMBER_ID = "953817484488040"

NUMERO_VENDEDOR = "573024751593"

# ===============================
# MENÚ
# ===============================
MENU_LOTES = (
    "🏡✨ *PROYECTOS DISPONIBLES* ✨🏡\n\n"
    "🌿 *Proyecto Vereda Santo domingo*\n"
    "📍 Mesitas del Colegio\n"
    "   1️⃣ Lote 500 m² 🎥🖼️\n"
    "   2️⃣ Lote 600 m² 🎥🖼️\n\n"
    "💎 *Proyecto Diamante*\n"
    "📍 Vereda Lucerna, Mesitas del Colegio\n"
    "   3️⃣ Lote 1.001 m² 🎥🖼️\n"
    "   4️⃣ Lote 1076 m² 🎥🖼️\n"
    "   6️⃣ Lote 1.001 m² 🎥🖼️\n"
    "   7️⃣ Lote 1107 m² 🎥🖼️\n"
    "   8️⃣ Lote 2657 m² 🎥🖼️\n"
    "   9️⃣ Lote 6 🎥🖼️\n"
    "   🔟 Lote 1107 m² 🎥🖼️"
)

# ===============================
# LOTES
# ===============================
lotes = {

"1":{
"proyecto":"Proyecto Vereda Santo domingo",
"nombre":"Lote 500 m²",
"ubicacion":"Vereda La Soledad, Mesitas del Colegio",
"tamano":"500 m²",
"precio":"$95.000.000 COP Negociables",
"descripcion":(
"📍 Ubicado a solo 7 minutos de la vía principal y a 15 minutos del casco urbano.\n\n"
"🏗️ Libre construcción.\n\n"
"💧⚡🔥 Servicios públicos disponibles (agua, luz y gas).\n\n"
"📄 Escritura pública individual."
),
"imagenes":[
    "https://i.imgur.com/4r5zHKB.jpeg",
    "https://i.imgur.com/Flm9SVU.jpeg",
    "https://i.imgur.com/lcOIDNO.jpeg",
    "https://i.imgur.com/Yd8dNJR.jpeg",
    "https://i.imgur.com/k2DKa1I.jpeg"
],
"video": "https://res.cloudinary.com/dkkt92sjo/video/upload/v1771451000/WhatsApp_Video_2026-02-18_at_4.36.00_PM_qksx8z.mp4"

},

"2":{
"proyecto":"Proyecto Vereda Santo domingo",
"nombre":"Lote 600 m²",
"ubicacion":"Vereda La Soledad, Mesitas del Colegio",
"tamano":"600 m²",
"precio":"$115.000.000 COP Negociables",
"descripcion":(
"📍 Ubicado a solo 7 minutos de la vía principal y a 15 minutos del casco urbano.\n\n"
"🏗️ Libre construcción.\n\n"
"💧⚡🔥 Servicios públicos disponibles (agua, luz y gas).\n\n"
"📄 Escritura pública individual."
),
"imagenes":[
    "https://i.imgur.com/lcOIDNO.jpeg",
    "https://i.imgur.com/k2DKa1I.jpeg",
    "https://i.imgur.com/4r5zHKB.jpeg",
    "https://i.imgur.com/Flm9SVU.jpeg",
    "https://i.imgur.com/Yd8dNJR.jpeg"
    
],
"video": "https://res.cloudinary.com/dkkt92sjo/video/upload/v1771451000/WhatsApp_Video_2026-02-18_at_4.36.00_PM_qksx8z.mp4"

},

"3":{
"proyecto":"Proyecto Diamante",
"nombre":"Lote 1.001 m²",
"ubicacion":"Vereda Lucerna, Mesitas del Colegio",
"tamano":"1.001 m²",
"precio":"$95.000.000 COP Negociables",
"descripcion":(
    "📄 Escritura pública individual.\n"
    "🏗️ Libertad total de construcción.\n"
    "🌳 Cuenta con árboles frutales.\n"
    "💧 Red de agua disponible.\n"
    "⚡ Servicio de energía eléctrica.\n"
    "💰 Precio negociable.\n"
    "🤝 Facilidad de pago disponible:\n"
    "🔹 50% de cuota inicial.\n"
    "🔹 50% financiado directamente.\n"
    "✨ Ideal para inversión o para construir la casa de tus sueños en un entorno natural y tranquilo."
),
"video":"https://res.cloudinary.com/dkkt92sjo/video/upload/WhatsApp_Video_2026-02-07_at_4.11.24_PM_jrzh3o.mp4",
"imagenes":[
    "https://i.imgur.com/Yx83SVy.jpeg",
    "https://i.imgur.com/HtbGspd.jpeg"
],

},

"4":{
"proyecto":"Proyecto Diamante",
"nombre":"Lote 1076 m²",
"ubicacion":"Vereda Lucerna, Mesitas del Colegio",
"tamano":"1076 m²",
"precio":"$100.000.000 COP",
"descripcion":(
    "📄 Escritura pública individual.\n"
    "🏗️ Libertad total de construcción.\n"
    "🌳 Cuenta con árboles frutales.\n"
    "💧 Red de agua disponible.\n"
    "⚡ Servicio de energía eléctrica.\n"
    "💰 Precio negociable.\n"
    "🤝 Facilidad de pago disponible:\n"
    "🔹 50% de cuota inicial.\n"
    "🔹 50% financiado directamente.\n"
    "✨ Ideal para inversión o para construir la casa de tus sueños en un entorno natural y tranquilo."
),
"video":"https://res.cloudinary.com/dkkt92sjo/video/upload/WhatsApp_Video_2026-02-07_at_4.11.24_PM_jrzh3o.mp4",
"imagenes":[
    "hhttps://i.imgur.com/hy0cZVq.jpeg",
    "https://i.imgur.com/T2OcVKj.jpeg"
],


},

"5":{
"proyecto":"Proyecto Vereda Pitala",
"nombre":"Lote 1107 m²",
"ubicacion":"Vereda Pitala",
"tamano":"1107 m²",
"precio":"$180.000.000 COP",
"descripcion":(
    "📄 Escritura pública individual.\n"
    "🏗️ Libertad total de construcción.\n"
    "🌳 Cuenta con árboles frutales.\n"
    "💧 Red de agua disponible.\n"
    "⚡ Servicio de energía eléctrica.\n"
    "💰 Precio negociable.\n"
    "Lote esquinero doble entrada con contador de agua\n"
    "🤝 Facilidad de pago disponible:\n"
    "🔹 50% de cuota inicial.\n"
    "🔹 50% financiado directamente.\n"
    "✨ Ideal para inversión o para construir la casa de tus sueños en un entorno natural y tranquilo."
),
"imagenes":[
    "https://i.imgur.com/yJqR7aU.jpeg",
    "https://i.imgur.com/l9vP9Vy.jpeg"
],
"video": "https://res.cloudinary.com/dkkt92sjo/video/upload/WhatsApp_Video_2026-02-07_at_4.11.24_PM_jrzh3o.mp4"

},

"6":{
"proyecto":"Proyecto Diamante",
"nombre":"Lote 2859 m² ",
"ubicacion":"Vereda Lucerna",
"tamano":"2859 m²",
"precio":"$180.000.000 COP",
"descripcion":(
    "📄 Escritura pública individual.\n"
    "🏗️ Libertad total de construcción.\n"
    "🌳 Cuenta con árboles frutales.\n"
    "💧 Red de agua disponible.\n"
    "⚡ Servicio de energía eléctrica.\n"
    "💰 Precio negociable.\n"
    "🤝 Facilidad de pago disponible:\n"
    "🔹 50% de cuota inicial.\n"
    "🔹 50% financiado directamente.\n"
    "✨ Ideal para inversión o para construir la casa de tus sueños en un entorno natural y tranquilo."
),
"imagenes":[
    "https://i.imgur.com/Yx83SVy.jpeg",
    "https://i.imgur.com/l9vP9Vy.jpeg"
],
"video": "https://res.cloudinary.com/dkkt92sjo/video/upload/WhatsApp_Video_2026-02-07_at_4.11.24_PM_jrzh3o.mp4"

},

"7":{
"proyecto":"Proyecto Diamante",
"nombre":"Lote 2657 m²",
"ubicacion":"Vereda Lucerna",
"tamano":"2657 m²",
"precio":"$150.000.000 COP",
"descripcion":(
    "📄 Escritura pública individual.\n"
    "🏗️ Libertad total de construcción.\n"
    "🌳 Cuenta con árboles frutales.\n"
    "💧 Red de agua disponible.\n"
    "⚡ Servicio de energía eléctrica.\n"
    "💰 Precio negociable.\n"
    "🤝 Facilidad de pago disponible:\n"
    "🔹 50% de cuota inicial.\n"
    "🔹 50% financiado directamente.\n"
    "✨ Ideal para inversión o para construir la casa de tus sueños en un entorno natural y tranquilo."
),
"imagenes":[
    "https://i.imgur.com/yJqR7aU.jpeg",
    "https://i.imgur.com/HtbGspd.jpeg"
],
"video": "https://res.cloudinary.com/dkkt92sjo/video/upload/WhatsApp_Video_2026-02-07_at_4.11.24_PM_jrzh3o.mp4"

},

"8":{
"proyecto":"Proyecto Diamante",
"nombre":"Lote 5",
"ubicacion":"Vereda Lucerna",
"tamano":"400 m²",
"precio":"$130.000.000 COP",
"descripcion":(
    "📄 Escritura pública individual.\n"
    "🏗️ Libertad total de construcción.\n"
    "🌳 Cuenta con árboles frutales.\n"
    "💧 Red de agua disponible.\n"
    "⚡ Servicio de energía eléctrica.\n"
    "💰 Precio negociable.\n"
    "🤝 Facilidad de pago disponible:\n"
    "🔹 50% de cuota inicial.\n"
    "🔹 50% financiado directamente.\n"
    "✨ Ideal para inversión o para construir la casa de tus sueños en un entorno natural y tranquilo."
),
"imagenes":[
    "link_imagen_1",
    "link_imagen_2"
],
"video": "https://res.cloudinary.com/dkkt92sjo/video/upload/WhatsApp_Video_2026-02-07_at_4.11.24_PM_jrzh3o.mp4"

},

"9":{
"proyecto":"Proyecto Diamante",
"nombre":"Lote 6",
"ubicacion":"Vereda Lucerna",
"tamano":"450 m²",
"precio":"$135.000.000 COP",
"descripcion":"Excelente oportunidad de inversión.",
"imagenes":[
    "https://i.imgur.com/T2OcVKj.jpeg",
    "https://i.imgur.com/Yx83SVy.jpeg"
],
"video": "https://res.cloudinary.com/dkkt92sjo/video/upload/WhatsApp_Video_2026-02-07_at_4.11.24_PM_jrzh3o.mp4"

},

"10":{
"proyecto":"Proyecto Diamante",
"nombre":"Lote 1107 m²",
"ubicacion":"Vereda Lucerna",
"tamano":"1071 m²",
"precio":"$140.000.000 COP",
"descripcion":"Lote premium con gran proyección.",
"imagenes":[
    "https://i.imgur.com/l9vP9Vy.jpeg",
    "https://i.imgur.com/hy0cZVq.jpeg"
],
"video": "https://res.cloudinary.com/dkkt92sjo/video/upload/WhatsApp_Video_2026-02-07_at_4.11.24_PM_jrzh3o.mp4"

}
}

estado_usuario={}
lote_seleccionado={}

# ===============================
# ENVÍOS
# ===============================
def enviar_mensaje(numero,mensaje):
    url=f"https://graph.facebook.com/v21.0/{PHONE_NUMBER_ID}/messages"
    headers={"Authorization":f"Bearer {WHATSAPP_TOKEN}","Content-Type":"application/json"}
    data={"messaging_product":"whatsapp","to":numero,"type":"text","text":{"body":mensaje}}
    requests.post(url,headers=headers,json=data)

def enviar_imagen(numero,link):
    url=f"https://graph.facebook.com/v21.0/{PHONE_NUMBER_ID}/messages"
    headers={"Authorization":f"Bearer {WHATSAPP_TOKEN}","Content-Type":"application/json"}
    data={"messaging_product":"whatsapp","to":numero,"type":"image","image":{"link":link}}
    requests.post(url,headers=headers,json=data)

def enviar_video(numero,link):
    url=f"https://graph.facebook.com/v21.0/{PHONE_NUMBER_ID}/messages"
    headers={"Authorization":f"Bearer {WHATSAPP_TOKEN}","Content-Type":"application/json"}
    data={"messaging_product":"whatsapp","to":numero,"type":"video","video":{"link":link}}
    requests.post(url,headers=headers,json=data)

def enviar_multimedia(numero,lote):
    if lote.get("video") and lote["video"] != "link_video_del_lote":
        enviar_video(numero,lote["video"])
        time.sleep(2)

    for imagen in lote.get("imagenes",[]):
        if imagen and "link_imagen" not in imagen:
            enviar_imagen(numero,imagen)
            time.sleep(2)

# ===============================
# BOT
# ===============================
def bot_respuesta(usuario,texto):

    if usuario not in estado_usuario:
        estado_usuario[usuario]="inicio"

    estado=estado_usuario[usuario]
    texto=texto.lower().strip()

    if estado=="inicio":
        estado_usuario[usuario]="menu"
        return "🏡✨ *¡BIENVENIDO!* ✨🏡\n\n👉 Escribe *1* para ver los proyectos disponibles."

    if estado=="menu":
        if texto=="1":
            estado_usuario[usuario]="ver_lotes"
            return MENU_LOTES
        return "👉 Escribe *1* para ver los proyectos disponibles."

    if estado=="ver_lotes":
        if texto in lotes:
            lote=lotes[texto]
            lote_seleccionado[usuario]=lote
            estado_usuario[usuario]="detalle_lote"

            enviar_multimedia(usuario,lote)

            return (
                f"🏡 *{lote['proyecto']}*\n"
                f"📌 {lote['nombre']}\n\n"
                f"📍 Ubicación: {lote['ubicacion']}\n"
                f"📐 Tamaño: {lote['tamano']}\n"
                f"💰 Precio: {lote['precio']}\n\n"
                f"{lote['descripcion']}\n\n"
                "👉 Escriba *1* si está interesado\n"
                "👉 Escriba *2* para ver otros lotes"
            )

        return MENU_LOTES

    if estado=="detalle_lote":
        if texto=="1":
            estado_usuario[usuario]="pedir_nombre"
            return "Excelente decisión 🙌\n\nPor favor escriba su *nombre completo*."
        if texto=="2":
            estado_usuario[usuario]="ver_lotes"
            return MENU_LOTES
        return "Elija una opción válida."

    if estado=="pedir_nombre":
        lote=lote_seleccionado.get(usuario)

        mensaje_vendedor=(
            "🚨 *NUEVO CLIENTE INTERESADO* 🚨\n\n"
            f"👤 Nombre: {texto}\n"
            f"📱 Número: {usuario}\n\n"
            f"🏡 Proyecto: {lote['proyecto']}\n"
            f"📌 Lote: {lote['nombre']}\n"
            f"💰 Precio: {lote['precio']}"
        )

        enviar_mensaje(NUMERO_VENDEDOR,mensaje_vendedor)
        estado_usuario[usuario]="menu"

        return "✅ Perfecto. Un asesor se comunicará contigo muy pronto."

    return "👉 Escribe *1* para comenzar."

# ===============================
# WEBHOOK
# ===============================
@app.route("/webhook",methods=["GET","POST"])
def webhook():

    if request.method=="GET":
        if request.args.get("hub.verify_token")==VERIFY_TOKEN:
            return request.args.get("hub.challenge")
        return "Error",403

    data=request.get_json()

    try:
        mensaje=data["entry"][0]["changes"][0]["value"]["messages"][0]["text"]["body"]
        numero=data["entry"][0]["changes"][0]["value"]["messages"][0]["from"]

        respuesta=bot_respuesta(numero,mensaje)
        enviar_mensaje(numero,respuesta)

    except Exception as e:
        print("ERROR:",e)

    return "ok",200

if __name__=="__main__":
    print("🤖 Bot iniciado")
    app.run(port=5000)

