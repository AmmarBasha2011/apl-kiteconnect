"""مولّد تلقائياً — مكتبة kiteconnect لـ APL.

مكتبة kiteconnect للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية kiteconnect، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

KITECONNECT_FUNCS = {
    "كيتيكونيكت_تيكير_كيت_تيكير": "kiteconnect.ticker.KiteTicker",
    "كيتيكونيكت_تيكير_كيت_تيكير_أغلق": "kiteconnect.ticker.KiteTicker.close",
    "كيتيكونيكت_تيكير_كيت_تيكير_إيقاف": "kiteconnect.ticker.KiteTicker.stop",
    "كيتيكونيكت_تيكير_كيت_تيكير_إيقاف_إعادة_محاولة": "kiteconnect.ticker.KiteTicker.stop_retry",
    "كيتيكونيكت_تيكير_كيت_تيكير_ريسوبسكريب": "kiteconnect.ticker.KiteTicker.resubscribe",
    "كيتيكونيكت_تيكير_كيت_تيكير_سوبسكريب": "kiteconnect.ticker.KiteTicker.subscribe",
    "كيتيكونيكت_تيكير_كيت_تيكير_ضبط_نمط": "kiteconnect.ticker.KiteTicker.set_mode",
    "كيتيكونيكت_تيكير_كيت_تيكير_كلينت_بروتوكول": "kiteconnect.ticker.KiteTickerClientProtocol",
    "كيتيكونيكت_تيكير_كيت_تيكير_كلينت_بروتوكول_عند_أغلق": "kiteconnect.ticker.KiteTickerClientProtocol.onClose",
    "كيتيكونيكت_تيكير_كيت_تيكير_كلينت_بروتوكول_عند_افتح": "kiteconnect.ticker.KiteTickerClientProtocol.onOpen",
    "كيتيكونيكت_تيكير_كيت_تيكير_كلينت_بروتوكول_عند_بونج": "kiteconnect.ticker.KiteTickerClientProtocol.onPong",
    "كيتيكونيكت_تيكير_كيت_تيكير_كلينت_بروتوكول_عند_كونيكت": "kiteconnect.ticker.KiteTickerClientProtocol.onConnect",
    "كيتيكونيكت_تيكير_كيت_تيكير_كلينت_بروتوكول_عند_ميساج": "kiteconnect.ticker.KiteTickerClientProtocol.onMessage",
    "كيتيكونيكت_تيكير_كيت_تيكير_كلينت_فاكتوري": "kiteconnect.ticker.KiteTickerClientFactory",
    "كيتيكونيكت_تيكير_كيت_تيكير_كلينت_فاكتوري_ستارتيد_كونيكتينج": "kiteconnect.ticker.KiteTickerClientFactory.startedConnecting",
    "كيتيكونيكت_تيكير_كيت_تيكير_كلينت_فاكتوري_سيند_نوريكونيكت": "kiteconnect.ticker.KiteTickerClientFactory.send_noreconnect",
    "كيتيكونيكت_تيكير_كيت_تيكير_كلينت_فاكتوري_كلينت_كونيكتيون_فيليد": "kiteconnect.ticker.KiteTickerClientFactory.clientConnectionFailed",
    "كيتيكونيكت_تيكير_كيت_تيكير_كلينت_فاكتوري_كلينت_كونيكتيون_لوست": "kiteconnect.ticker.KiteTickerClientFactory.clientConnectionLost",
    "كيتيكونيكت_تيكير_كيت_تيكير_كونيكت": "kiteconnect.ticker.KiteTicker.connect",
    "كيتيكونيكت_تيكير_كيت_تيكير_هل_كونيكتيد": "kiteconnect.ticker.KiteTicker.is_connected",
    "كيتيكونيكت_تيكير_كيت_تيكير_ونسوبسكريب": "kiteconnect.ticker.KiteTicker.unsubscribe",
    "كيتيكونيكت_كونيكت_كيت_كونيكت": "kiteconnect.connect.KiteConnect",
    "كيتيكونيكت_كونيكت_كيت_كونيكت_احذف_جت": "kiteconnect.connect.KiteConnect.delete_gtt",
    "كيتيكونيكت_كونيكت_كيت_كونيكت_باسكيت_وردير_مارجينس": "kiteconnect.connect.KiteConnect.basket_order_margins",
    "كيتيكونيكت_كونيكت_كيت_كونيكت_بروفيل": "kiteconnect.connect.KiteConnect.profile",
    "كيتيكونيكت_كونيكت_كيت_كونيكت_بلاك_اوتوسليك_وردير": "kiteconnect.connect.KiteConnect.place_autoslice_order",
    "كيتيكونيكت_كونيكت_كيت_كونيكت_بلاك_جت": "kiteconnect.connect.KiteConnect.place_gtt",
    "كيتيكونيكت_كونيكت_كيت_كونيكت_بلاك_مف_سيب": "kiteconnect.connect.KiteConnect.place_mf_sip",
    "كيتيكونيكت_كونيكت_كيت_كونيكت_بلاك_مف_وردير": "kiteconnect.connect.KiteConnect.place_mf_order",
    "كيتيكونيكت_كونيكت_كيت_كونيكت_بلاك_وردير": "kiteconnect.connect.KiteConnect.place_order",
    "كيتيكونيكت_كونيكت_كيت_كونيكت_بوسيتيونس": "kiteconnect.connect.KiteConnect.positions",
    "كيتيكونيكت_كونيكت_كيت_كونيكت_تراديس": "kiteconnect.connect.KiteConnect.trades",
    "كيتيكونيكت_كونيكت_كيت_كونيكت_تريجير_مدى": "kiteconnect.connect.KiteConnect.trigger_range",
    "كيتيكونيكت_كونيكت_كيت_كونيكت_جلب_اوكتيون_ينسترومينتس": "kiteconnect.connect.KiteConnect.get_auction_instruments",
    "كيتيكونيكت_كونيكت_كيت_كونيكت_جلب_جت": "kiteconnect.connect.KiteConnect.get_gtt",
    "كيتيكونيكت_كونيكت_كيت_كونيكت_جلب_جتس": "kiteconnect.connect.KiteConnect.get_gtts",
    "كيتيكونيكت_كونيكت_كيت_كونيكت_جلب_فيرتوال_كونتراكت_نوت": "kiteconnect.connect.KiteConnect.get_virtual_contract_note",
    "كيتيكونيكت_كونيكت_كيت_كونيكت_جينيرات_سيسيون": "kiteconnect.connect.KiteConnect.generate_session",
    "كيتيكونيكت_كونيكت_كيت_كونيكت_رينيو_اكسيس_توكين": "kiteconnect.connect.KiteConnect.renew_access_token",
    "كيتيكونيكت_كونيكت_كيت_كونيكت_ضبط_اكسيس_توكين": "kiteconnect.connect.KiteConnect.set_access_token",
    "كيتيكونيكت_كونيكت_كيت_كونيكت_ضبط_سيسيون_يكسبيري_هوك": "kiteconnect.connect.KiteConnect.set_session_expiry_hook",
    "كيتيكونيكت_كونيكت_كيت_كونيكت_كانسيل_مف_سيب": "kiteconnect.connect.KiteConnect.cancel_mf_sip",
    "كيتيكونيكت_كونيكت_كيت_كونيكت_كانسيل_مف_وردير": "kiteconnect.connect.KiteConnect.cancel_mf_order",
    "كيتيكونيكت_كونيكت_كيت_كونيكت_كانسيل_وردير": "kiteconnect.connect.KiteConnect.cancel_order",
    "كيتيكونيكت_كونيكت_كيت_كونيكت_كوت": "kiteconnect.connect.KiteConnect.quote",
    "كيتيكونيكت_كونيكت_كيت_كونيكت_كونفيرت_بوسيتيون": "kiteconnect.connect.KiteConnect.convert_position",
    "كيتيكونيكت_كونيكت_كيت_كونيكت_لتب": "kiteconnect.connect.KiteConnect.ltp",
    "كيتيكونيكت_كونيكت_كيت_كونيكت_لوجين_ورل": "kiteconnect.connect.KiteConnect.login_url",
    "كيتيكونيكت_كونيكت_كيت_كونيكت_مارجينس": "kiteconnect.connect.KiteConnect.margins",
    "كيتيكونيكت_كونيكت_كيت_كونيكت_مف_سيبس": "kiteconnect.connect.KiteConnect.mf_sips",
    "كيتيكونيكت_كونيكت_كيت_كونيكت_مف_هولدينجس": "kiteconnect.connect.KiteConnect.mf_holdings",
    "كيتيكونيكت_كونيكت_كيت_كونيكت_مف_ورديرس": "kiteconnect.connect.KiteConnect.mf_orders",
    "كيتيكونيكت_كونيكت_كيت_كونيكت_مف_ينسترومينتس": "kiteconnect.connect.KiteConnect.mf_instruments",
    "كيتيكونيكت_كونيكت_كيت_كونيكت_موديفي_جت": "kiteconnect.connect.KiteConnect.modify_gtt",
    "كيتيكونيكت_كونيكت_كيت_كونيكت_موديفي_مف_سيب": "kiteconnect.connect.KiteConnect.modify_mf_sip",
    "كيتيكونيكت_كونيكت_كيت_كونيكت_موديفي_وردير": "kiteconnect.connect.KiteConnect.modify_order",
    "كيتيكونيكت_كونيكت_كيت_كونيكت_هولدينجس": "kiteconnect.connect.KiteConnect.holdings",
    "كيتيكونيكت_كونيكت_كيت_كونيكت_هيستوريكال_بيانات": "kiteconnect.connect.KiteConnect.historical_data",
    "كيتيكونيكت_كونيكت_كيت_كونيكت_وردير_تراديس": "kiteconnect.connect.KiteConnect.order_trades",
    "كيتيكونيكت_كونيكت_كيت_كونيكت_وردير_مارجينس": "kiteconnect.connect.KiteConnect.order_margins",
    "كيتيكونيكت_كونيكت_كيت_كونيكت_وردير_هيستوري": "kiteconnect.connect.KiteConnect.order_history",
    "كيتيكونيكت_كونيكت_كيت_كونيكت_ورديرس": "kiteconnect.connect.KiteConnect.orders",
    "كيتيكونيكت_كونيكت_كيت_كونيكت_وهلك": "kiteconnect.connect.KiteConnect.ohlc",
    "كيتيكونيكت_كونيكت_كيت_كونيكت_يكسيت_وردير": "kiteconnect.connect.KiteConnect.exit_order",
    "كيتيكونيكت_كونيكت_كيت_كونيكت_ينسترومينتس": "kiteconnect.connect.KiteConnect.instruments",
    "كيتيكونيكت_كونيكت_كيت_كونيكت_ينفاليدات_اكسيس_توكين": "kiteconnect.connect.KiteConnect.invalidate_access_token",
    "كيتيكونيكت_كونيكت_كيت_كونيكت_ينفاليدات_ريفريش_توكين": "kiteconnect.connect.KiteConnect.invalidate_refresh_token",
    "كيتيكونيكت_يكسيبتيونس_بيانات_استثناء": "kiteconnect.exceptions.DataException",
    "كيتيكونيكت_يكسيبتيونس_بيرميسيون_استثناء": "kiteconnect.exceptions.PermissionException",
    "كيتيكونيكت_يكسيبتيونس_توكين_استثناء": "kiteconnect.exceptions.TokenException",
    "كيتيكونيكت_يكسيبتيونس_جينيرال_استثناء": "kiteconnect.exceptions.GeneralException",
    "كيتيكونيكت_يكسيبتيونس_كيت_استثناء": "kiteconnect.exceptions.KiteException",
    "كيتيكونيكت_يكسيبتيونس_نيتورك_استثناء": "kiteconnect.exceptions.NetworkException",
    "كيتيكونيكت_يكسيبتيونس_وردير_استثناء": "kiteconnect.exceptions.OrderException",
    "كيتيكونيكت_يكسيبتيونس_ينبوت_استثناء": "kiteconnect.exceptions.InputException",
}

KITECONNECT_CONSTS = {
    "كيتيكونيكت_تيكير_كيت_تيكير_MODE_FULL": "kiteconnect.ticker.KiteTicker.MODE_FULL",
    "كيتيكونيكت_تيكير_كيت_تيكير_MODE_LTP": "kiteconnect.ticker.KiteTicker.MODE_LTP",
    "كيتيكونيكت_تيكير_كيت_تيكير_MODE_QUOTE": "kiteconnect.ticker.KiteTicker.MODE_QUOTE",
    "كيتيكونيكت_تيكير_كيت_تيكير_ROOT_URI": "kiteconnect.ticker.KiteTicker.ROOT_URI",
    "كيتيكونيكت_تيكير_كيت_تيكير_ريكونيكت_MAX_DELAY": "kiteconnect.ticker.KiteTicker.RECONNECT_MAX_DELAY",
    "كيتيكونيكت_تيكير_كيت_تيكير_ريكونيكت_MAX_TRIES": "kiteconnect.ticker.KiteTicker.RECONNECT_MAX_TRIES",
    "كيتيكونيكت_تيكير_كيت_تيكير_كلينت_بروتوكول_PING_ينتيرفال": "kiteconnect.ticker.KiteTickerClientProtocol.PING_INTERVAL",
    "كيتيكونيكت_تيكير_كيت_تيكير_كلينت_بروتوكول_كيباليف_ينتيرفال": "kiteconnect.ticker.KiteTickerClientProtocol.KEEPALIVE_INTERVAL",
    "كيتيكونيكت_تيكير_كيت_تيكير_كونيكت_مهلة": "kiteconnect.ticker.KiteTicker.CONNECT_TIMEOUT",
    "كيتيكونيكت_كونيكت_PY2": "kiteconnect.connect.PY2",
    "كيتيكونيكت_كونيكت_كيت_كونيكت_GTT_TYPE_OCO": "kiteconnect.connect.KiteConnect.GTT_TYPE_OCO",
    "كيتيكونيكت_كونيكت_كيت_كونيكت_GTT_TYPE_سينجل": "kiteconnect.connect.KiteConnect.GTT_TYPE_SINGLE",
    "كيتيكونيكت_كونيكت_كيت_كونيكت_GTT_ستاتوس_اكتيف": "kiteconnect.connect.KiteConnect.GTT_STATUS_ACTIVE",
    "كيتيكونيكت_كونيكت_كيت_كونيكت_GTT_ستاتوس_تريجيريد": "kiteconnect.connect.KiteConnect.GTT_STATUS_TRIGGERED",
    "كيتيكونيكت_كونيكت_كيت_كونيكت_GTT_ستاتوس_ديسابليد": "kiteconnect.connect.KiteConnect.GTT_STATUS_DISABLED",
    "كيتيكونيكت_كونيكت_كيت_كونيكت_GTT_ستاتوس_ديليتيد": "kiteconnect.connect.KiteConnect.GTT_STATUS_DELETED",
    "كيتيكونيكت_كونيكت_كيت_كونيكت_GTT_ستاتوس_ريجيكتيد": "kiteconnect.connect.KiteConnect.GTT_STATUS_REJECTED",
    "كيتيكونيكت_كونيكت_كيت_كونيكت_GTT_ستاتوس_كانسيليد": "kiteconnect.connect.KiteConnect.GTT_STATUS_CANCELLED",
    "كيتيكونيكت_كونيكت_كيت_كونيكت_GTT_ستاتوس_منتهي": "kiteconnect.connect.KiteConnect.GTT_STATUS_EXPIRED",
    "كيتيكونيكت_كونيكت_كيت_كونيكت_ORDER_TYPE_LIMIT": "kiteconnect.connect.KiteConnect.ORDER_TYPE_LIMIT",
    "كيتيكونيكت_كونيكت_كيت_كونيكت_ORDER_TYPE_SL": "kiteconnect.connect.KiteConnect.ORDER_TYPE_SL",
    "كيتيكونيكت_كونيكت_كيت_كونيكت_ORDER_TYPE_SLM": "kiteconnect.connect.KiteConnect.ORDER_TYPE_SLM",
    "كيتيكونيكت_كونيكت_كيت_كونيكت_ORDER_TYPE_ماركيت": "kiteconnect.connect.KiteConnect.ORDER_TYPE_MARKET",
    "كيتيكونيكت_كونيكت_كيت_كونيكت_بوسيتيون_TYPE_DAY": "kiteconnect.connect.KiteConnect.POSITION_TYPE_DAY",
    "كيتيكونيكت_كونيكت_كيت_كونيكت_بوسيتيون_TYPE_وفيرنيغت": "kiteconnect.connect.KiteConnect.POSITION_TYPE_OVERNIGHT",
    "كيتيكونيكت_كونيكت_كيت_كونيكت_ترانساكتيون_TYPE_BUY": "kiteconnect.connect.KiteConnect.TRANSACTION_TYPE_BUY",
    "كيتيكونيكت_كونيكت_كيت_كونيكت_ترانساكتيون_TYPE_SELL": "kiteconnect.connect.KiteConnect.TRANSACTION_TYPE_SELL",
    "كيتيكونيكت_كونيكت_كيت_كونيكت_ستاتوس_ريجيكتيد": "kiteconnect.connect.KiteConnect.STATUS_REJECTED",
    "كيتيكونيكت_كونيكت_كيت_كونيكت_ستاتوس_كانسيليد": "kiteconnect.connect.KiteConnect.STATUS_CANCELLED",
    "كيتيكونيكت_كونيكت_كيت_كونيكت_ستاتوس_كومبليت": "kiteconnect.connect.KiteConnect.STATUS_COMPLETE",
    "كيتيكونيكت_كونيكت_كيت_كونيكت_ضرب_CNC": "kiteconnect.connect.KiteConnect.PRODUCT_CNC",
    "كيتيكونيكت_كونيكت_كيت_كونيكت_ضرب_CO": "kiteconnect.connect.KiteConnect.PRODUCT_CO",
    "كيتيكونيكت_كونيكت_كيت_كونيكت_ضرب_MIS": "kiteconnect.connect.KiteConnect.PRODUCT_MIS",
    "كيتيكونيكت_كونيكت_كيت_كونيكت_ضرب_NRML": "kiteconnect.connect.KiteConnect.PRODUCT_NRML",
    "كيتيكونيكت_كونيكت_كيت_كونيكت_فاريتي_AMO": "kiteconnect.connect.KiteConnect.VARIETY_AMO",
    "كيتيكونيكت_كونيكت_كيت_كونيكت_فاريتي_CO": "kiteconnect.connect.KiteConnect.VARIETY_CO",
    "كيتيكونيكت_كونيكت_كيت_كونيكت_فاريتي_اوكتيون": "kiteconnect.connect.KiteConnect.VARIETY_AUCTION",
    "كيتيكونيكت_كونيكت_كيت_كونيكت_فاريتي_ريجولار": "kiteconnect.connect.KiteConnect.VARIETY_REGULAR",
    "كيتيكونيكت_كونيكت_كيت_كونيكت_فاريتي_يسيبيرج": "kiteconnect.connect.KiteConnect.VARIETY_ICEBERG",
    "كيتيكونيكت_كونيكت_كيت_كونيكت_فاليديتي_DAY": "kiteconnect.connect.KiteConnect.VALIDITY_DAY",
    "كيتيكونيكت_كونيكت_كيت_كونيكت_فاليديتي_IOC": "kiteconnect.connect.KiteConnect.VALIDITY_IOC",
    "كيتيكونيكت_كونيكت_كيت_كونيكت_فاليديتي_TTL": "kiteconnect.connect.KiteConnect.VALIDITY_TTL",
    "كيتيكونيكت_كونيكت_كيت_كونيكت_مارجين_كوموديتي": "kiteconnect.connect.KiteConnect.MARGIN_COMMODITY",
    "كيتيكونيكت_كونيكت_كيت_كونيكت_مارجين_يكويتي": "kiteconnect.connect.KiteConnect.MARGIN_EQUITY",
    "كيتيكونيكت_كونيكت_كيت_كونيكت_ماركيت_بروتيكتيون_AUTO": "kiteconnect.connect.KiteConnect.MARKET_PROTECTION_AUTO",
    "كيتيكونيكت_كونيكت_كيت_كونيكت_يكستشانج_BCD": "kiteconnect.connect.KiteConnect.EXCHANGE_BCD",
    "كيتيكونيكت_كونيكت_كيت_كونيكت_يكستشانج_BFO": "kiteconnect.connect.KiteConnect.EXCHANGE_BFO",
    "كيتيكونيكت_كونيكت_كيت_كونيكت_يكستشانج_BSE": "kiteconnect.connect.KiteConnect.EXCHANGE_BSE",
    "كيتيكونيكت_كونيكت_كيت_كونيكت_يكستشانج_CDS": "kiteconnect.connect.KiteConnect.EXCHANGE_CDS",
    "كيتيكونيكت_كونيكت_كيت_كونيكت_يكستشانج_MCX": "kiteconnect.connect.KiteConnect.EXCHANGE_MCX",
    "كيتيكونيكت_كونيكت_كيت_كونيكت_يكستشانج_NFO": "kiteconnect.connect.KiteConnect.EXCHANGE_NFO",
    "كيتيكونيكت_كونيكت_كيت_كونيكت_يكستشانج_NSE": "kiteconnect.connect.KiteConnect.EXCHANGE_NSE",
}

IMPORT_MODULES = ['kiteconnect', 'kiteconnect.connect', 'kiteconnect.exceptions', 'kiteconnect.ticker']
IMPORT_CHECK = r"(?<![\w.])(?:kiteconnect)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

KITECONNECT_HELP = [
    "# kiteconnect - مكتبة kiteconnect للغة APL",
]

_KITECONNECT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _kiteconnect_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in KITECONNECT_CONSTS:
        return KITECONNECT_CONSTS[word]
    if word in KITECONNECT_FUNCS:
        return KITECONNECT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def KITECONNECT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _KITECONNECT_TOKEN.sub(_kiteconnect_replace, text)
