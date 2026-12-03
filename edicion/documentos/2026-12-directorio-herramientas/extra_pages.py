CHECK = [
 ("¿Es el token oficial?", "El contrato coincide con el de la web y el de CoinGecko.", "CoinGecko", "Contrato distinto, sin web o sin auditoría."),
 ("Market cap frente a FDV", "¿Cuánto supply falta por salir al mercado?", "CoinGecko", "FDV más de 3 veces el market cap."),
 ("Desbloqueos de los próximos 3 meses", "Fechas y % del supply que se libera.", "Tokenomist · DefiLlama", "Más de un 5 % del supply en un mes."),
 ("¿Genera ingresos reales?", "Comisiones, ingresos y TVL, y cómo evolucionan.", "DefiLlama · Token Terminal", "El TVL sube solo por precio; ingresos casi cero."),
 ("¿Quién lo tiene?", "Top holders y wallets conectadas entre sí.", "Bubblemaps · Arkham", "Pocas wallets (conectadas) con más del 30–40 %."),
 ("Liquidez y volumen", "¿Podrías salir sin hundir el precio?", "DexScreener · CoinGecko", "Liquidez muy baja frente al market cap."),
 ("¿Qué hace el smart money?", "Fondos y ballenas: ¿acumulan o envían a exchanges?", "Nansen · Arkham", "Grandes wallets mandando tokens a exchanges."),
 ("Apalancamiento", "Funding, open interest y zonas de liquidación.", "Coinglass", "Funding muy alto y OI en máximos: largos sobrecargados."),
 ("Sentimiento", "¿Euforia o miedo?", "Fear & Greed · Santiment", "Euforia extrema: no persigas el precio."),
 ("Entorno macro", "Tipos, liquidez y próxima reunión de la Fed.", "CME FedWatch · FRED", "Sorpresa de tipos o liquidez cayendo."),
]
def checklist():
    rows = "".join(f'''<div class="ck"><span class="bx"></span><div class="cq"><b>{i+1}. {q}</b><span>{d}</span></div>
      <div class="ctool">{t}</div><div class="cflag">🚩 {f}</div></div>''' for i, (q, d, t, f) in enumerate(CHECK))
    return f'''<div class="kick">Regalo para alumnos · 1</div><h2>Checklist antes de comprar cualquier cripto</h2>
    <div class="sub">10 preguntas, cada una con su herramienta del directorio. Si salen 2 o más banderas rojas, no entres o entra con muy poco.</div>
    <div class="ckh"><span></span><span>Pregunta</span><span>Dónde mirarlo</span><span>Bandera roja (orientativa)</span></div>{rows}
    <div class="plan"><b>Mi plan antes de pulsar comprar</b>
      <div class="pl"><span>Precio(s) de entrada (escalonados)</span><i></i></div>
      <div class="pl"><span>% de mi cartera</span><i></i></div>
      <div class="pl"><span>Dónde vendo / qué invalida la idea</span><i></i></div></div>'''

FAV = [
 ("TradingView", "tradingview.com", "F", "Mis zonas de compra en el gráfico semanal, Fibonacci y soportes.", "Pongo alertas en cada zona y no miro el gráfico cada hora: cuando salta la alerta, reviso."),
 ("Coinglass", "coinglass.com", "F", "Mapa de liquidaciones, funding y open interest antes de abrir un trade.", "Si el funding está disparado y el OI en máximos, espero: suele venir un barrido."),
 ("DefiLlama", "defillama.com", "G", "Ver si un protocolo gana dinero de verdad y cuánto token se va a desbloquear.", "Comparo ingresos con el market cap: así sé si está caro o barato frente a sus rivales."),
 ("DexScreener", "dexscreener.com", "G", "Primera mirada a cualquier memecoin: liquidez, edad del par y compras vs ventas.", "Si el par tiene horas y la liquidez es mínima, ni lo miro dos veces."),
 ("Arkham", "arkm.com", "F", "Seguir wallets de fondos y ballenas, y ver si mandan tokens a exchanges.", "Antes de comprar algo grande, miro si las wallets top están vendiendo."),
]
BAD = {"G": ("GRATIS", "g"), "F": ("FREEMIUM", "f"), "P": ("DE PAGO", "p")}
def favs():
    cards = "".join(f'''<a class="fav" href="https://{u}"><div class="fn">{i+1}</div><div class="fb"><div class="ct"><b>{n}</b><span class="bd {BAD[t][1]}">{BAD[t][0]}</span></div>
      <div class="url">{u} ↗</div><p><em>Para qué la uso:</em> {a}</p><p class="tip">💡 <em>Mi truco:</em> {b}</p></div></a>''' for i, (n, u, t, a, b) in enumerate(FAV))
    return f'''<div class="kick">Regalo para alumnos · 2</div><h2>Mis 5 favoritas y cómo las uso</h2>
    <div class="sub">De las 36, estas son las que abro cada semana.</div><div class="favs">{cards}</div>'''

STEPS = [
 ("DexScreener", "dexscreener.com", "30 s", ["Edad del par: ¿horas o meses?", "Liquidez frente al market cap.", "Compras vs ventas y número de makers.", "¿Quién lo promociona? (X, Telegram)."],
  "Par de pocas horas, liquidez mínima, todo compras de 2–3 wallets."),
 ("RugCheck", "rugcheck.xyz", "30 s", ["Mint authority: ¿revocada?", "Freeze authority: ¿revocada?", "Liquidez (LP) quemada o bloqueada.", "% de los 10 mayores holders."],
  "Mint o freeze activos: pueden crear más tokens o congelar tu wallet."),
 ("Bubblemaps", "bubblemaps.io", "30 s", ["Busca burbujas unidas entre sí.", "Suma el % que controla cada clúster.", "Mira si el clúster recibió el token del dev."],
  "Un clúster conectado con más del 20 % repartido en muchas wallets."),
 ("Solscan", "solscan.io", "30 s", ["Abre la wallet del creador.", "¿Lanzó otros tokens antes? ¿Qué pasó con ellos?", "¿Ha movido tokens a exchanges?"],
  "Dev que ya lanzó y vendió otros tokens."),
]
def rug():
    st = "".join(f'''<div class="st"><div class="sn">{i+1}</div><div class="sb"><div class="ct"><b>{n}</b><span class="tm">⏱ {tm}</span></div><div class="url">{u} ↗</div>
      <ul>{"".join(f"<li>{x}</li>" for x in L)}</ul><div class="cflag big">🚩 {f}</div></div></div>''' for i, (n, u, tm, L, f) in enumerate(STEPS))
    return f'''<div class="kick">Regalo para alumnos · 3</div><h2>Cómo detectar un rug en 2 minutos</h2>
    <div class="sub">Memecoins de Solana. Cuatro pasos de 30 segundos, siempre en este orden.</div><div class="steps">{st}</div>
    <div class="sem"><div class="sg"><b>🟢 VERDE</b>Mint y freeze revocados, LP bloqueada, sin clústeres raros y dev limpio.</div>
      <div class="sy"><b>🟡 AMARILLO</b>Una sola bandera roja: entra con muy poco o espera.</div>
      <div class="sr"><b>🔴 ROJO</b>Mint/freeze activos o un clúster que controla el supply: fuera.</div></div>
    <div class="note">Aunque pase los cuatro pasos, un token "limpio" también puede caer un 90 %. Solo dinero que puedas perder.</div>'''
