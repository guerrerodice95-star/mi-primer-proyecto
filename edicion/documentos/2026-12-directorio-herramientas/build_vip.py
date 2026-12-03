import json
from extra_pages import checklist, favs, rug
T = {  # name, url, tier, short description
 "c1": ("Categoría 01", "Análisis fundamental cripto", "Qué gana el protocolo, cuánto vale y cuánto token se va a soltar.", [
   ("DefiLlama","defillama.com","G","TVL, comisiones, ingresos y desbloqueos de miles de protocolos."),
   ("Token Terminal","tokenterminal.com","F","Ingresos, beneficio y P/S de protocolos, como si fueran empresas."),
   ("Artemis","artemis.xyz","F","Métricas por cadena y sector para ver qué ecosistema crece de verdad."),
   ("Tokenomist","tokenomist.ai","F","Calendario de desbloqueos y emisión de más de 500 tokens."),
   ("Messari","messari.io","F","Informes, rondas de inversión y tokenomics de cada proyecto."),
   ("CoinGecko","coingecko.com","G","La primera ficha de cualquier token: supply, FDV y contratos.")]),
 "c2": ("Categoría 02", "On-chain: wallets y flujos", "Seguir el dinero real: quién compra, quién vende y a dónde va.", [
   ("Nansen","nansen.ai","F","Etiquetas de smart money, flujos por token y alertas."),
   ("Arkham","arkm.com","F","Quién está detrás de cada wallet y a quién le envía fondos."),
   ("Dune","dune.com","F","Miles de dashboards públicos de todas las cadenas."),
   ("Glassnode","glassnode.com","F","En qué parte del ciclo está BTC/ETH según la red."),
   ("Santiment","santiment.net","F","On-chain + sentimiento social + actividad de desarrollo."),
   ("CryptoQuant","cryptoquant.com","F","Flujos de exchanges, mineros y apalancamiento en BTC.")]),
 "c3": ("Categoría 03", "Solana y memecoins", "Las herramientas del día a día en las trincheras.", [
   ("DexScreener","dexscreener.com","G","Gráficos, liquidez y compras vs ventas de cualquier par."),
   ("Birdeye","birdeye.so","F","Holders, trades por wallet y tendencias en Solana."),
   ("Solscan","solscan.io","F","Explorador de Solana: transacciones, mint y holders."),
   ("RugCheck","rugcheck.xyz","G","Filtro rápido de riesgo: autoridades, holders y liquidez."),
   ("Bubblemaps","bubblemaps.io","F","Wallets conectadas entre sí y supply oculto."),
   ("GMGN","gmgn.ai","G","Seguimiento de wallets rentables y filtros de tokens nuevos.")]),
 "c4": ("Categoría 04", "Derivados, sentimiento y noticias", "Cómo está posicionado el mercado y qué se está contando.", [
   ("Coinglass","coinglass.com","F","Liquidaciones, funding, open interest y ETF de BTC."),
   ("Alternative.me","alternative.me/crypto/fear-and-greed-index","G","Índice de miedo y codicia del mercado cripto."),
   ("Lookonchain","x.com/lookonchain","G","Movimientos de ballenas y fondos al momento."),
   ("Galaxy Research","galaxy.com/insights/research","G","Informes institucionales gratuitos."),
   ("Delphi Digital","delphidigital.io","P","Investigación en profundidad de sectores cripto."),
   ("The Block","theblock.co","F","Noticias y dashboards de datos del sector.")]),
 "c5": ("Categoría 05", "Acciones", "Ver la empresa, leer sus cuentas y compararla con el sector.", [
   ("TradingView","tradingview.com","F","Gráficos de todo, alertas y screener."),
   ("Finviz","finviz.com","F","Screener y mapa de calor de la bolsa de EE. UU."),
   ("Koyfin","koyfin.com","F","Fundamentales, estimaciones y comparativas visuales."),
   ("Seeking Alpha","seekingalpha.com","P","Análisis, ratings y transcripciones de resultados."),
   ("Simply Wall St","simplywall.st","F","Fundamentales de un vistazo con su “snowflake”."),
   ("StockAnalysis","stockanalysis.com","F","Cuentas, ratios y dividendos limpios y rápidos."),
   ("SEC EDGAR","sec.gov/edgar","G","La fuente oficial: 10-K, 10-Q e insiders."),
   ("Dataroma","dataroma.com","G","Qué compran y venden los grandes inversores (13F).")]),
 "c6": ("Categoría 06", "Macro y contexto", "Tipos, liquidez, inflación y calendario económico.", [
   ("FRED","fred.stlouisfed.org","G","Tipos, M2, inflación y miles de series de la Fed."),
   ("CME FedWatch","cmegroup.com/markets/interest-rates/cme-fedwatch-tool.html","G","Qué espera el mercado de cada reunión de la Fed."),
   ("Trading Economics","tradingeconomics.com","F","Indicadores macro de casi todos los países."),
   ("Investing.com","investing.com","F","Calendario económico y cotizaciones en español.")]),
}
BADGE = {"G": ('GRATIS', 'g'), "F": ('FREEMIUM', 'f'), "P": ('DE PAGO', 'p')}
def short(u): return u.split("/")[0]
def cat(key):
    k, t, sub, items = T[key]
    cards = "".join(f'''<a class="card" href="https://{u}"><div class="ct"><b>{n}</b><span class="bd {BADGE[tier][1]}">{BADGE[tier][0]}</span></div>
      <div class="url">{short(u)} ↗</div><p>{d}</p></a>''' for n, u, tier, d in items)
    return f'<div class="cat"><div class="kick">{k}</div><h2>{t}</h2><div class="sub">{sub}</div><div class="grid">{cards}</div></div>'
def page(n, body):
    return f'''<section class="pg"><div class="hdr"><img src="logo.png"><span>DIRECTORIO DE HERRAMIENTAS · CRIPTO, ON-CHAIN Y BOLSA</span><b>THE CRYPTONS</b></div>
      {body}<div class="ftr"><span>Directorio de herramientas</span><span>{n}</span></div></section>'''
legend = '''<div class="legend"><div><span class="bd g">GRATIS</span> se usa entero sin pagar</div><div><span class="bd f">FREEMIUM</span> plan gratis útil y otro de pago con más datos</div><div><span class="bd p">DE PAGO</span> lo valioso está tras suscripción</div></div>'''
cover = '''<section class="pg cover"><div class="cv">
  <img class="lg" src="logo.png"><div class="kick">THE CRYPTONS · INVESTIGACIÓN</div>
  <h1>DIRECTORIO DE<br><em>HERRAMIENTAS</em></h1>
  <div class="cs">Cripto · On-chain · Acciones</div><div class="cs y">36 páginas y apps, cada una con su etiqueta</div>
  <div class="cl">''' + legend + '''</div>
  <div class="howto"><b>Cómo usarlo</b>Cruza siempre al menos dos fuentes: un dato aislado no es una tesis. Los planes cambian a menudo, así que mira la web antes de pagar.</div>
  <div class="cvip">Material exclusivo para alumnos de <b>The Cryptons VIP</b></div>
</div></section>'''
VIP = open("vip.html").read()
html = f'''<!doctype html><html lang="es"><head><meta charset="utf-8"><title>Directorio de herramientas · The Cryptons</title><link rel="stylesheet" href="style.css"></head><body>
{cover}
{page(2, cat("c1") + cat("c2"))}
{page(3, cat("c3") + cat("c4"))}
{page(4, cat("c5") + cat("c6"))}
{page(5, checklist())}
{page(6, favs())}
{page(7, rug())}
</body></html>'''
open("doc_vip.html", "w").write(html)
