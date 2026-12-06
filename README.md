# مكتبة kiteconnect للغة APL

مكتبة kiteconnect للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `kiteconnect`.

## التثبيت

```
عمار مكتبة تحميل kiteconnect
```

أو من داخل مشروعك:

```apl
استورد kiteconnect
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `kiteconnect`، فلازم تكون متسطبة:

```
pip install kiteconnect
```

## الكلمات اللي بتضيفها

**127 عنصراً عربياً** (الدوال: 75، الثوابت: 52).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كيتيكونيكت_تيكير_كيت_تيكير` | `kiteconnect.ticker.KiteTicker` | دالة |
| `كيتيكونيكت_تيكير_كيت_تيكير_أغلق` | `kiteconnect.ticker.KiteTicker.close` | دالة |
| `كيتيكونيكت_تيكير_كيت_تيكير_إيقاف` | `kiteconnect.ticker.KiteTicker.stop` | دالة |
| `كيتيكونيكت_تيكير_كيت_تيكير_إيقاف_إعادة_محاولة` | `kiteconnect.ticker.KiteTicker.stop_retry` | دالة |
| `كيتيكونيكت_تيكير_كيت_تيكير_ريسوبسكريب` | `kiteconnect.ticker.KiteTicker.resubscribe` | دالة |
| `كيتيكونيكت_تيكير_كيت_تيكير_سوبسكريب` | `kiteconnect.ticker.KiteTicker.subscribe` | دالة |
| `كيتيكونيكت_تيكير_كيت_تيكير_ضبط_نمط` | `kiteconnect.ticker.KiteTicker.set_mode` | دالة |
| `كيتيكونيكت_تيكير_كيت_تيكير_كلينت_بروتوكول` | `kiteconnect.ticker.KiteTickerClientProtocol` | دالة |
| `كيتيكونيكت_تيكير_كيت_تيكير_كلينت_بروتوكول_عند_أغلق` | `kiteconnect.ticker.KiteTickerClientProtocol.onClose` | دالة |
| `كيتيكونيكت_تيكير_كيت_تيكير_كلينت_بروتوكول_عند_افتح` | `kiteconnect.ticker.KiteTickerClientProtocol.onOpen` | دالة |
| `كيتيكونيكت_تيكير_كيت_تيكير_كلينت_بروتوكول_عند_بونج` | `kiteconnect.ticker.KiteTickerClientProtocol.onPong` | دالة |
| `كيتيكونيكت_تيكير_كيت_تيكير_كلينت_بروتوكول_عند_كونيكت` | `kiteconnect.ticker.KiteTickerClientProtocol.onConnect` | دالة |
| `كيتيكونيكت_تيكير_كيت_تيكير_كلينت_بروتوكول_عند_ميساج` | `kiteconnect.ticker.KiteTickerClientProtocol.onMessage` | دالة |
| `كيتيكونيكت_تيكير_كيت_تيكير_كلينت_فاكتوري` | `kiteconnect.ticker.KiteTickerClientFactory` | دالة |
| `كيتيكونيكت_تيكير_كيت_تيكير_كلينت_فاكتوري_ستارتيد_كونيكتينج` | `kiteconnect.ticker.KiteTickerClientFactory.startedConnecting` | دالة |
| `كيتيكونيكت_تيكير_كيت_تيكير_كلينت_فاكتوري_سيند_نوريكونيكت` | `kiteconnect.ticker.KiteTickerClientFactory.send_noreconnect` | دالة |
| `كيتيكونيكت_تيكير_كيت_تيكير_كلينت_فاكتوري_كلينت_كونيكتيون_فيليد` | `kiteconnect.ticker.KiteTickerClientFactory.clientConnectionFailed` | دالة |
| `كيتيكونيكت_تيكير_كيت_تيكير_كلينت_فاكتوري_كلينت_كونيكتيون_لوست` | `kiteconnect.ticker.KiteTickerClientFactory.clientConnectionLost` | دالة |
| `كيتيكونيكت_تيكير_كيت_تيكير_كونيكت` | `kiteconnect.ticker.KiteTicker.connect` | دالة |
| `كيتيكونيكت_تيكير_كيت_تيكير_هل_كونيكتيد` | `kiteconnect.ticker.KiteTicker.is_connected` | دالة |
| `كيتيكونيكت_تيكير_كيت_تيكير_ونسوبسكريب` | `kiteconnect.ticker.KiteTicker.unsubscribe` | دالة |
| `كيتيكونيكت_كونيكت_كيت_كونيكت` | `kiteconnect.connect.KiteConnect` | دالة |
| `كيتيكونيكت_كونيكت_كيت_كونيكت_احذف_جت` | `kiteconnect.connect.KiteConnect.delete_gtt` | دالة |
| `كيتيكونيكت_كونيكت_كيت_كونيكت_باسكيت_وردير_مارجينس` | `kiteconnect.connect.KiteConnect.basket_order_margins` | دالة |
| `كيتيكونيكت_كونيكت_كيت_كونيكت_بروفيل` | `kiteconnect.connect.KiteConnect.profile` | دالة |
| `كيتيكونيكت_كونيكت_كيت_كونيكت_بلاك_اوتوسليك_وردير` | `kiteconnect.connect.KiteConnect.place_autoslice_order` | دالة |
| `كيتيكونيكت_كونيكت_كيت_كونيكت_بلاك_جت` | `kiteconnect.connect.KiteConnect.place_gtt` | دالة |
| `كيتيكونيكت_كونيكت_كيت_كونيكت_بلاك_مف_سيب` | `kiteconnect.connect.KiteConnect.place_mf_sip` | دالة |
| `كيتيكونيكت_كونيكت_كيت_كونيكت_بلاك_مف_وردير` | `kiteconnect.connect.KiteConnect.place_mf_order` | دالة |
| `كيتيكونيكت_كونيكت_كيت_كونيكت_بلاك_وردير` | `kiteconnect.connect.KiteConnect.place_order` | دالة |
| `كيتيكونيكت_كونيكت_كيت_كونيكت_بوسيتيونس` | `kiteconnect.connect.KiteConnect.positions` | دالة |
| `كيتيكونيكت_كونيكت_كيت_كونيكت_تراديس` | `kiteconnect.connect.KiteConnect.trades` | دالة |
| `كيتيكونيكت_كونيكت_كيت_كونيكت_تريجير_مدى` | `kiteconnect.connect.KiteConnect.trigger_range` | دالة |
| `كيتيكونيكت_كونيكت_كيت_كونيكت_جلب_اوكتيون_ينسترومينتس` | `kiteconnect.connect.KiteConnect.get_auction_instruments` | دالة |
| `كيتيكونيكت_كونيكت_كيت_كونيكت_جلب_جت` | `kiteconnect.connect.KiteConnect.get_gtt` | دالة |
| `كيتيكونيكت_كونيكت_كيت_كونيكت_جلب_جتس` | `kiteconnect.connect.KiteConnect.get_gtts` | دالة |
| `كيتيكونيكت_كونيكت_كيت_كونيكت_جلب_فيرتوال_كونتراكت_نوت` | `kiteconnect.connect.KiteConnect.get_virtual_contract_note` | دالة |
| `كيتيكونيكت_كونيكت_كيت_كونيكت_جينيرات_سيسيون` | `kiteconnect.connect.KiteConnect.generate_session` | دالة |
| `كيتيكونيكت_كونيكت_كيت_كونيكت_رينيو_اكسيس_توكين` | `kiteconnect.connect.KiteConnect.renew_access_token` | دالة |
| `كيتيكونيكت_كونيكت_كيت_كونيكت_ضبط_اكسيس_توكين` | `kiteconnect.connect.KiteConnect.set_access_token` | دالة |
| `كيتيكونيكت_كونيكت_كيت_كونيكت_ضبط_سيسيون_يكسبيري_هوك` | `kiteconnect.connect.KiteConnect.set_session_expiry_hook` | دالة |
| `كيتيكونيكت_كونيكت_كيت_كونيكت_كانسيل_مف_سيب` | `kiteconnect.connect.KiteConnect.cancel_mf_sip` | دالة |
| `كيتيكونيكت_كونيكت_كيت_كونيكت_كانسيل_مف_وردير` | `kiteconnect.connect.KiteConnect.cancel_mf_order` | دالة |
| `كيتيكونيكت_كونيكت_كيت_كونيكت_كانسيل_وردير` | `kiteconnect.connect.KiteConnect.cancel_order` | دالة |
| `كيتيكونيكت_كونيكت_كيت_كونيكت_كوت` | `kiteconnect.connect.KiteConnect.quote` | دالة |
| `كيتيكونيكت_كونيكت_كيت_كونيكت_كونفيرت_بوسيتيون` | `kiteconnect.connect.KiteConnect.convert_position` | دالة |
| `كيتيكونيكت_كونيكت_كيت_كونيكت_لتب` | `kiteconnect.connect.KiteConnect.ltp` | دالة |
| `كيتيكونيكت_كونيكت_كيت_كونيكت_لوجين_ورل` | `kiteconnect.connect.KiteConnect.login_url` | دالة |
| `كيتيكونيكت_كونيكت_كيت_كونيكت_مارجينس` | `kiteconnect.connect.KiteConnect.margins` | دالة |
| `كيتيكونيكت_كونيكت_كيت_كونيكت_مف_سيبس` | `kiteconnect.connect.KiteConnect.mf_sips` | دالة |
| `كيتيكونيكت_كونيكت_كيت_كونيكت_مف_هولدينجس` | `kiteconnect.connect.KiteConnect.mf_holdings` | دالة |
| `كيتيكونيكت_كونيكت_كيت_كونيكت_مف_ورديرس` | `kiteconnect.connect.KiteConnect.mf_orders` | دالة |
| `كيتيكونيكت_كونيكت_كيت_كونيكت_مف_ينسترومينتس` | `kiteconnect.connect.KiteConnect.mf_instruments` | دالة |
| `كيتيكونيكت_كونيكت_كيت_كونيكت_موديفي_جت` | `kiteconnect.connect.KiteConnect.modify_gtt` | دالة |
| `كيتيكونيكت_كونيكت_كيت_كونيكت_موديفي_مف_سيب` | `kiteconnect.connect.KiteConnect.modify_mf_sip` | دالة |
| `كيتيكونيكت_كونيكت_كيت_كونيكت_موديفي_وردير` | `kiteconnect.connect.KiteConnect.modify_order` | دالة |
| `كيتيكونيكت_كونيكت_كيت_كونيكت_هولدينجس` | `kiteconnect.connect.KiteConnect.holdings` | دالة |
| `كيتيكونيكت_كونيكت_كيت_كونيكت_هيستوريكال_بيانات` | `kiteconnect.connect.KiteConnect.historical_data` | دالة |
| `كيتيكونيكت_كونيكت_كيت_كونيكت_وردير_تراديس` | `kiteconnect.connect.KiteConnect.order_trades` | دالة |
| `كيتيكونيكت_كونيكت_كيت_كونيكت_وردير_مارجينس` | `kiteconnect.connect.KiteConnect.order_margins` | دالة |
| `كيتيكونيكت_كونيكت_كيت_كونيكت_وردير_هيستوري` | `kiteconnect.connect.KiteConnect.order_history` | دالة |
| `كيتيكونيكت_كونيكت_كيت_كونيكت_ورديرس` | `kiteconnect.connect.KiteConnect.orders` | دالة |
| `كيتيكونيكت_كونيكت_كيت_كونيكت_وهلك` | `kiteconnect.connect.KiteConnect.ohlc` | دالة |
| `كيتيكونيكت_كونيكت_كيت_كونيكت_يكسيت_وردير` | `kiteconnect.connect.KiteConnect.exit_order` | دالة |
| `كيتيكونيكت_كونيكت_كيت_كونيكت_ينسترومينتس` | `kiteconnect.connect.KiteConnect.instruments` | دالة |
| `كيتيكونيكت_كونيكت_كيت_كونيكت_ينفاليدات_اكسيس_توكين` | `kiteconnect.connect.KiteConnect.invalidate_access_token` | دالة |
| `كيتيكونيكت_كونيكت_كيت_كونيكت_ينفاليدات_ريفريش_توكين` | `kiteconnect.connect.KiteConnect.invalidate_refresh_token` | دالة |
| `كيتيكونيكت_يكسيبتيونس_بيانات_استثناء` | `kiteconnect.exceptions.DataException` | دالة |
| `كيتيكونيكت_يكسيبتيونس_بيرميسيون_استثناء` | `kiteconnect.exceptions.PermissionException` | دالة |
| `كيتيكونيكت_يكسيبتيونس_توكين_استثناء` | `kiteconnect.exceptions.TokenException` | دالة |
| `كيتيكونيكت_يكسيبتيونس_جينيرال_استثناء` | `kiteconnect.exceptions.GeneralException` | دالة |
| `كيتيكونيكت_يكسيبتيونس_كيت_استثناء` | `kiteconnect.exceptions.KiteException` | دالة |
| `كيتيكونيكت_يكسيبتيونس_نيتورك_استثناء` | `kiteconnect.exceptions.NetworkException` | دالة |
| `كيتيكونيكت_يكسيبتيونس_وردير_استثناء` | `kiteconnect.exceptions.OrderException` | دالة |
| `كيتيكونيكت_يكسيبتيونس_ينبوت_استثناء` | `kiteconnect.exceptions.InputException` | دالة |
| `كيتيكونيكت_تيكير_كيت_تيكير_MODE_FULL` | `kiteconnect.ticker.KiteTicker.MODE_FULL` | ثابت |
| `كيتيكونيكت_تيكير_كيت_تيكير_MODE_LTP` | `kiteconnect.ticker.KiteTicker.MODE_LTP` | ثابت |
| `كيتيكونيكت_تيكير_كيت_تيكير_MODE_QUOTE` | `kiteconnect.ticker.KiteTicker.MODE_QUOTE` | ثابت |
| `كيتيكونيكت_تيكير_كيت_تيكير_ROOT_URI` | `kiteconnect.ticker.KiteTicker.ROOT_URI` | ثابت |
| `كيتيكونيكت_تيكير_كيت_تيكير_ريكونيكت_MAX_DELAY` | `kiteconnect.ticker.KiteTicker.RECONNECT_MAX_DELAY` | ثابت |
| `كيتيكونيكت_تيكير_كيت_تيكير_ريكونيكت_MAX_TRIES` | `kiteconnect.ticker.KiteTicker.RECONNECT_MAX_TRIES` | ثابت |
| `كيتيكونيكت_تيكير_كيت_تيكير_كلينت_بروتوكول_PING_ينتيرفال` | `kiteconnect.ticker.KiteTickerClientProtocol.PING_INTERVAL` | ثابت |
| `كيتيكونيكت_تيكير_كيت_تيكير_كلينت_بروتوكول_كيباليف_ينتيرفال` | `kiteconnect.ticker.KiteTickerClientProtocol.KEEPALIVE_INTERVAL` | ثابت |
| `كيتيكونيكت_تيكير_كيت_تيكير_كونيكت_مهلة` | `kiteconnect.ticker.KiteTicker.CONNECT_TIMEOUT` | ثابت |
| `كيتيكونيكت_كونيكت_PY2` | `kiteconnect.connect.PY2` | ثابت |
| `كيتيكونيكت_كونيكت_كيت_كونيكت_GTT_TYPE_OCO` | `kiteconnect.connect.KiteConnect.GTT_TYPE_OCO` | ثابت |
| `كيتيكونيكت_كونيكت_كيت_كونيكت_GTT_TYPE_سينجل` | `kiteconnect.connect.KiteConnect.GTT_TYPE_SINGLE` | ثابت |
| `كيتيكونيكت_كونيكت_كيت_كونيكت_GTT_ستاتوس_اكتيف` | `kiteconnect.connect.KiteConnect.GTT_STATUS_ACTIVE` | ثابت |
| `كيتيكونيكت_كونيكت_كيت_كونيكت_GTT_ستاتوس_تريجيريد` | `kiteconnect.connect.KiteConnect.GTT_STATUS_TRIGGERED` | ثابت |
| `كيتيكونيكت_كونيكت_كيت_كونيكت_GTT_ستاتوس_ديسابليد` | `kiteconnect.connect.KiteConnect.GTT_STATUS_DISABLED` | ثابت |
| `كيتيكونيكت_كونيكت_كيت_كونيكت_GTT_ستاتوس_ديليتيد` | `kiteconnect.connect.KiteConnect.GTT_STATUS_DELETED` | ثابت |
| `كيتيكونيكت_كونيكت_كيت_كونيكت_GTT_ستاتوس_ريجيكتيد` | `kiteconnect.connect.KiteConnect.GTT_STATUS_REJECTED` | ثابت |
| `كيتيكونيكت_كونيكت_كيت_كونيكت_GTT_ستاتوس_كانسيليد` | `kiteconnect.connect.KiteConnect.GTT_STATUS_CANCELLED` | ثابت |
| `كيتيكونيكت_كونيكت_كيت_كونيكت_GTT_ستاتوس_منتهي` | `kiteconnect.connect.KiteConnect.GTT_STATUS_EXPIRED` | ثابت |
| `كيتيكونيكت_كونيكت_كيت_كونيكت_ORDER_TYPE_LIMIT` | `kiteconnect.connect.KiteConnect.ORDER_TYPE_LIMIT` | ثابت |
| `كيتيكونيكت_كونيكت_كيت_كونيكت_ORDER_TYPE_SL` | `kiteconnect.connect.KiteConnect.ORDER_TYPE_SL` | ثابت |
| `كيتيكونيكت_كونيكت_كيت_كونيكت_ORDER_TYPE_SLM` | `kiteconnect.connect.KiteConnect.ORDER_TYPE_SLM` | ثابت |
| `كيتيكونيكت_كونيكت_كيت_كونيكت_ORDER_TYPE_ماركيت` | `kiteconnect.connect.KiteConnect.ORDER_TYPE_MARKET` | ثابت |
| `كيتيكونيكت_كونيكت_كيت_كونيكت_بوسيتيون_TYPE_DAY` | `kiteconnect.connect.KiteConnect.POSITION_TYPE_DAY` | ثابت |
| `كيتيكونيكت_كونيكت_كيت_كونيكت_بوسيتيون_TYPE_وفيرنيغت` | `kiteconnect.connect.KiteConnect.POSITION_TYPE_OVERNIGHT` | ثابت |
| `كيتيكونيكت_كونيكت_كيت_كونيكت_ترانساكتيون_TYPE_BUY` | `kiteconnect.connect.KiteConnect.TRANSACTION_TYPE_BUY` | ثابت |
| `كيتيكونيكت_كونيكت_كيت_كونيكت_ترانساكتيون_TYPE_SELL` | `kiteconnect.connect.KiteConnect.TRANSACTION_TYPE_SELL` | ثابت |
| `كيتيكونيكت_كونيكت_كيت_كونيكت_ستاتوس_ريجيكتيد` | `kiteconnect.connect.KiteConnect.STATUS_REJECTED` | ثابت |
| `كيتيكونيكت_كونيكت_كيت_كونيكت_ستاتوس_كانسيليد` | `kiteconnect.connect.KiteConnect.STATUS_CANCELLED` | ثابت |
| `كيتيكونيكت_كونيكت_كيت_كونيكت_ستاتوس_كومبليت` | `kiteconnect.connect.KiteConnect.STATUS_COMPLETE` | ثابت |
| `كيتيكونيكت_كونيكت_كيت_كونيكت_ضرب_CNC` | `kiteconnect.connect.KiteConnect.PRODUCT_CNC` | ثابت |
| `كيتيكونيكت_كونيكت_كيت_كونيكت_ضرب_CO` | `kiteconnect.connect.KiteConnect.PRODUCT_CO` | ثابت |
| `كيتيكونيكت_كونيكت_كيت_كونيكت_ضرب_MIS` | `kiteconnect.connect.KiteConnect.PRODUCT_MIS` | ثابت |
| `كيتيكونيكت_كونيكت_كيت_كونيكت_ضرب_NRML` | `kiteconnect.connect.KiteConnect.PRODUCT_NRML` | ثابت |
| `كيتيكونيكت_كونيكت_كيت_كونيكت_فاريتي_AMO` | `kiteconnect.connect.KiteConnect.VARIETY_AMO` | ثابت |
| `كيتيكونيكت_كونيكت_كيت_كونيكت_فاريتي_CO` | `kiteconnect.connect.KiteConnect.VARIETY_CO` | ثابت |
| `كيتيكونيكت_كونيكت_كيت_كونيكت_فاريتي_اوكتيون` | `kiteconnect.connect.KiteConnect.VARIETY_AUCTION` | ثابت |
| `كيتيكونيكت_كونيكت_كيت_كونيكت_فاريتي_ريجولار` | `kiteconnect.connect.KiteConnect.VARIETY_REGULAR` | ثابت |
| `كيتيكونيكت_كونيكت_كيت_كونيكت_فاريتي_يسيبيرج` | `kiteconnect.connect.KiteConnect.VARIETY_ICEBERG` | ثابت |
| `كيتيكونيكت_كونيكت_كيت_كونيكت_فاليديتي_DAY` | `kiteconnect.connect.KiteConnect.VALIDITY_DAY` | ثابت |
| `كيتيكونيكت_كونيكت_كيت_كونيكت_فاليديتي_IOC` | `kiteconnect.connect.KiteConnect.VALIDITY_IOC` | ثابت |
| `كيتيكونيكت_كونيكت_كيت_كونيكت_فاليديتي_TTL` | `kiteconnect.connect.KiteConnect.VALIDITY_TTL` | ثابت |
| `كيتيكونيكت_كونيكت_كيت_كونيكت_مارجين_كوموديتي` | `kiteconnect.connect.KiteConnect.MARGIN_COMMODITY` | ثابت |
| `كيتيكونيكت_كونيكت_كيت_كونيكت_مارجين_يكويتي` | `kiteconnect.connect.KiteConnect.MARGIN_EQUITY` | ثابت |
| `كيتيكونيكت_كونيكت_كيت_كونيكت_ماركيت_بروتيكتيون_AUTO` | `kiteconnect.connect.KiteConnect.MARKET_PROTECTION_AUTO` | ثابت |
| `كيتيكونيكت_كونيكت_كيت_كونيكت_يكستشانج_BCD` | `kiteconnect.connect.KiteConnect.EXCHANGE_BCD` | ثابت |
| `كيتيكونيكت_كونيكت_كيت_كونيكت_يكستشانج_BFO` | `kiteconnect.connect.KiteConnect.EXCHANGE_BFO` | ثابت |
| `كيتيكونيكت_كونيكت_كيت_كونيكت_يكستشانج_BSE` | `kiteconnect.connect.KiteConnect.EXCHANGE_BSE` | ثابت |
| `كيتيكونيكت_كونيكت_كيت_كونيكت_يكستشانج_CDS` | `kiteconnect.connect.KiteConnect.EXCHANGE_CDS` | ثابت |
| `كيتيكونيكت_كونيكت_كيت_كونيكت_يكستشانج_MCX` | `kiteconnect.connect.KiteConnect.EXCHANGE_MCX` | ثابت |
| `كيتيكونيكت_كونيكت_كيت_كونيكت_يكستشانج_NFO` | `kiteconnect.connect.KiteConnect.EXCHANGE_NFO` | ثابت |
| `كيتيكونيكت_كونيكت_كيت_كونيكت_يكستشانج_NSE` | `kiteconnect.connect.KiteConnect.EXCHANGE_NSE` | ثابت |
