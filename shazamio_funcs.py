"""مولّد تلقائياً — مكتبة shazamio لـ APL.

مكتبة shazamio للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية shazamio، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SHAZAMIO_FUNCS = {
    "شازاميو_ابل_بارس_ابل_إلى_شازام_مفاتيح": "shazamio.apple.parse_apple_to_shazam_keys",
    "شازاميو_ابي_شازام": "shazamio.api.Shazam",
    "شازاميو_ابي_شازام_أغلق": "shazamio.api.Shazam.close",
    "شازاميو_ابي_شازام_تراك_اباوت": "shazamio.api.Shazam.track_about",
    "شازاميو_ابي_شازام_تراك_مفاتيح_فروم_ابل_يدس": "shazamio.api.Shazam.track_keys_from_apple_ids",
    "شازاميو_ابي_شازام_توب_سيتي_تراكس": "shazamio.api.Shazam.top_city_tracks",
    "شازاميو_ابي_شازام_توب_كاونتري_تراكس": "shazamio.api.Shazam.top_country_tracks",
    "شازاميو_ابي_شازام_توب_كاونتري_جينر_تراكس": "shazamio.api.Shazam.top_country_genre_tracks",
    "شازاميو_ابي_شازام_توب_ورلد_تراكس": "shazamio.api.Shazam.top_world_tracks",
    "شازاميو_ابي_شازام_توب_ورلد_جينر_تراكس": "shazamio.api.Shazam.top_world_genre_tracks",
    "شازاميو_ابي_شازام_جلب_ياوتوب_بيانات": "shazamio.api.Shazam.get_youtube_data",
    "شازاميو_ابي_شازام_ريكوجنيز": "shazamio.api.Shazam.recognize",
    "شازاميو_ابي_شازام_سيرتش_تراكس_فيا_يتونيس": "shazamio.api.Shazam.search_tracks_via_itunes",
    "شازاميو_ابي_شازام_سيند_ريكوجنيز_ريكويست_ف_2": "shazamio.api.Shazam.send_recognize_request_v2",
    "شازاميو_تشارتس_بارس_تشارت_كسف": "shazamio.charts.parse_chart_csv",
    "شازاميو_تيبيهينتس_شازام_ريسبونس": "shazamio.typehints.ShazamResponse",
    "شازاميو_تيبيهينتس_كاونتري_كود": "shazamio.typehints.CountryCode",
    "شازاميو_جيو_جيو_سيرفيك": "shazamio.geo.GeoService",
    "شازاميو_جيو_جيو_سيرفيك_سيتي_ورل_اسم": "shazamio.geo.GeoService.city_url_name",
    "شازاميو_جيو_جيو_سيرفيك_كاونتري_ورل_اسم": "shazamio.geo.GeoService.country_url_name",
    "شازاميو_ستشيماس_تشارتس_تشارت_تراك": "shazamio.schemas.charts.ChartTrack",
    "شازاميو_ستشيماس_موديلس_أساس_يد_نوع_موديل": "shazamio.schemas.models.BaseIdTypeModel",
    "شازاميو_ستشيماس_موديلس_ارتيست_سيكتيون": "shazamio.schemas.models.ArtistSection",
    "شازاميو_ستشيماس_موديلس_اكتيون_موديل": "shazamio.schemas.models.ActionModel",
    "شازاميو_ستشيماس_موديلس_بيكون_بيانات_ليريكس_سيكتيون": "shazamio.schemas.models.BeaconDataLyricsSection",
    "شازاميو_ستشيماس_موديلس_تراك_معلومات": "shazamio.schemas.models.TrackInfo",
    "شازاميو_ستشيماس_موديلس_تراك_معلومات_موديل_بوست_ينيت": "shazamio.schemas.models.TrackInfo.model_post_init",
    "شازاميو_ستشيماس_موديلس_توب_تراكس_موديل": "shazamio.schemas.models.TopTracksModel",
    "شازاميو_ستشيماس_موديلس_ريسبونس_تراك": "shazamio.schemas.models.ResponseTrack",
    "شازاميو_ستشيماس_موديلس_ريلاتيد_سيكتيون": "shazamio.schemas.models.RelatedSection",
    "شازاميو_ستشيماس_موديلس_سونج_سيكتيون": "shazamio.schemas.models.SongSection",
    "شازاميو_ستشيماس_موديلس_سونج_ميتا_باجيس": "shazamio.schemas.models.SongMetaPages",
    "شازاميو_ستشيماس_موديلس_سونج_ميتاداتا": "shazamio.schemas.models.SongMetadata",
    "شازاميو_ستشيماس_موديلس_شار_موديل": "shazamio.schemas.models.ShareModel",
    "شازاميو_ستشيماس_موديلس_طابق_موديل": "shazamio.schemas.models.MatchModel",
    "شازاميو_ستشيماس_موديلس_فيديو_سيكتيون": "shazamio.schemas.models.VideoSection",
    "شازاميو_ستشيماس_موديلس_لوكاتيون_موديل": "shazamio.schemas.models.LocationModel",
    "شازاميو_ستشيماس_موديلس_ليريكس_سيكتيون": "shazamio.schemas.models.LyricsSection",
    "شازاميو_ستشيماس_موديلس_هوب_بروفيدير": "shazamio.schemas.models.HubProvider",
    "شازاميو_ستشيماس_موديلس_هوب_بروفيدير_اكتيون": "shazamio.schemas.models.HubProviderAction",
    "شازاميو_ستشيماس_موديلس_ياوتوب_بيانات": "shazamio.schemas.models.YoutubeData",
    "شازاميو_ستشيماس_موديلس_ياوتوب_بيانات_موديل_بوست_ينيت": "shazamio.schemas.models.YoutubeData.model_post_init",
    "شازاميو_ستشيماس_موديلس_ياوتوب_ديمينسيونس": "shazamio.schemas.models.YoutubeDimensions",
    "شازاميو_ستشيماس_موديلس_ياوتوب_يماج": "shazamio.schemas.models.YoutubeImage",
    "شازاميو_سيرياليزيرس_سيرياليز": "shazamio.serializers.Serialize",
    "شازاميو_سيرياليزيرس_سيرياليز_تراك": "shazamio.serializers.Serialize.track",
    "شازاميو_سيرياليزيرس_سيرياليز_فول_تراك": "shazamio.serializers.Serialize.full_track",
    "شازاميو_سيرياليزيرس_سيرياليز_ياوتوب": "shazamio.serializers.Serialize.youtube",
    "شازاميو_كلينت_HTTP_كلينت": "shazamio.client.HTTPClient",
    "شازاميو_كلينت_HTTP_كلينت_أغلق": "shazamio.client.HTTPClient.close",
    "شازاميو_كلينت_HTTP_كلينت_ريكويست": "shazamio.client.HTTPClient.request",
    "شازاميو_كلينت_HTTP_كلينت_ريكويست_نص": "shazamio.client.HTTPClient.request_text",
    "شازاميو_كلينت_HTTP_كلينت_عند_ريكويست_بدء": "shazamio.client.HTTPClient.on_request_start",
    "شازاميو_كونفيرتير_كونفيرتير": "shazamio.converter.Converter",
    "شازاميو_كونفيرتير_كونفيرتير_بيانات_سيرتش": "shazamio.converter.Converter.data_search",
    "شازاميو_ميسك_ديفيك": "shazamio.misc.Device",
    "شازاميو_ميسك_ريكويست": "shazamio.misc.Request",
    "شازاميو_ميسك_ريكويست_هيديرس": "shazamio.misc.Request.headers",
    "شازاميو_ميسك_شازام_ورل": "shazamio.misc.ShazamUrl",
    "شازاميو_وتيلس_فاليدات_جسون": "shazamio.utils.validate_json",
    "شازاميو_يتونيس_بارس_يتونيس_تراك_يدس": "shazamio.itunes.parse_itunes_track_ids",
    "شازاميو_يكسيبتيونس_باد_ابل_يدس": "shazamio.exceptions.BadAppleIds",
    "شازاميو_يكسيبتيونس_باد_بارس_بيانات": "shazamio.exceptions.BadParseData",
    "شازاميو_يكسيبتيونس_باد_ريسبونس_ستاتوس": "shazamio.exceptions.BadResponseStatus",
    "شازاميو_يكسيبتيونس_باد_سيتي_اسم": "shazamio.exceptions.BadCityName",
    "شازاميو_يكسيبتيونس_باد_كاونتري_اسم": "shazamio.exceptions.BadCountryName",
    "شازاميو_يكسيبتيونس_باد_كونتينت_نوع": "shazamio.exceptions.BadContentType",
    "شازاميو_يكسيبتيونس_باد_ميثود": "shazamio.exceptions.BadMethod",
    "شازاميو_يكسيبتيونس_فيليد_ديكود_جسون": "shazamio.exceptions.FailedDecodeJson",
    "شازاميو_يكسيبتيونس_معدل_ليميتيد": "shazamio.exceptions.RateLimited",
    "شازاميو_ينتيرفاسيس_كلينت_HTTP_كلينت_ينتيرفاك": "shazamio.interfaces.client.HTTPClientInterface",
    "شازاميو_ينتيرفاسيس_كلينت_HTTP_كلينت_ينتيرفاك_ريكويست": "shazamio.interfaces.client.HTTPClientInterface.request",
    "شازاميو_ينتيرفاسيس_كلينت_HTTP_كلينت_ينتيرفاك_ريكويست_نص": "shazamio.interfaces.client.HTTPClientInterface.request_text",
    "شازاميو_ينومس_جينر_موسيك": "shazamio.enums.GenreMusic",
}

SHAZAMIO_CONSTS = {
    "شازاميو_ابل_APPLE_TO_شازام_كونتينت_TYPE": "shazamio.apple.APPLE_TO_SHAZAM_CONTENT_TYPE",
    "شازاميو_ابي_APPLE_TO_شازام_كونتينت_TYPE": "shazamio.api.APPLE_TO_SHAZAM_CONTENT_TYPE",
    "شازاميو_ابي_CHART_كونتينت_TYPE": "shazamio.api.CHART_CONTENT_TYPE",
    "شازاميو_ابي_نافذة_ثوانٍ": "shazamio.api.WINDOW_SECONDS",
    "شازاميو_ابي_يتونيس_سيرتش_MAX_LIMIT": "shazamio.api.ITUNES_SEARCH_MAX_LIMIT",
    "شازاميو_ابي_يتونيس_سيرتش_كونتينت_TYPE": "shazamio.api.ITUNES_SEARCH_CONTENT_TYPE",
    "شازاميو_تشارتس_CHART_كونتينت_TYPE": "shazamio.charts.CHART_CONTENT_TYPE",
    "شازاميو_ميسك_ديفيك_WEB": "shazamio.misc.Device.WEB",
    "شازاميو_ميسك_ديفيك_اندرويد": "shazamio.misc.Device.ANDROID",
    "شازاميو_ميسك_ديفيك_يفون": "shazamio.misc.Device.IPHONE",
    "شازاميو_ميسك_ريكويست_TIME_ZONE": "shazamio.misc.Request.TIME_ZONE",
    "شازاميو_ميسك_شازام_ورل_ABOUT_TRACK": "shazamio.misc.ShazamUrl.ABOUT_TRACK",
    "شازاميو_ميسك_شازام_ورل_APPLE_IDS_TO_TRACK_KEYS": "shazamio.misc.ShazamUrl.APPLE_IDS_TO_TRACK_KEYS",
    "شازاميو_ميسك_شازام_ورل_TOP_CITY_تراكس": "shazamio.misc.ShazamUrl.TOP_CITY_TRACKS",
    "شازاميو_ميسك_شازام_ورل_TOP_WORLD_GENRE_تراكس": "shazamio.misc.ShazamUrl.TOP_WORLD_GENRE_TRACKS",
    "شازاميو_ميسك_شازام_ورل_TOP_WORLD_تراكس": "shazamio.misc.ShazamUrl.TOP_WORLD_TRACKS",
    "شازاميو_ميسك_شازام_ورل_TOP_كاونتري_GENRE_تراكس": "shazamio.misc.ShazamUrl.TOP_COUNTRY_GENRE_TRACKS",
    "شازاميو_ميسك_شازام_ورل_TOP_كاونتري_تراكس": "shazamio.misc.ShazamUrl.TOP_COUNTRY_TRACKS",
    "شازاميو_ميسك_شازام_ورل_سيرتش_FROM_FILE": "shazamio.misc.ShazamUrl.SEARCH_FROM_FILE",
    "شازاميو_ميسك_شازام_ورل_لوكاتيونس": "shazamio.misc.ShazamUrl.LOCATIONS",
    "شازاميو_ميسك_شازام_ورل_ياوتوب_VIDEO": "shazamio.misc.ShazamUrl.YOUTUBE_VIDEO",
    "شازاميو_ميسك_شازام_ورل_يتونيس_سيرتش": "shazamio.misc.ShazamUrl.ITUNES_SEARCH",
    "شازاميو_يتونيس_يتونيس_سيرتش_MAX_LIMIT": "shazamio.itunes.ITUNES_SEARCH_MAX_LIMIT",
    "شازاميو_يتونيس_يتونيس_سيرتش_كونتينت_TYPE": "shazamio.itunes.ITUNES_SEARCH_CONTENT_TYPE",
}

IMPORT_MODULES = ['shazamio', 'shazamio.api', 'shazamio.apple', 'shazamio.charts', 'shazamio.client', 'shazamio.converter', 'shazamio.enums', 'shazamio.exceptions', 'shazamio.geo', 'shazamio.interfaces.client', 'shazamio.itunes', 'shazamio.misc', 'shazamio.schemas.charts', 'shazamio.schemas.models', 'shazamio.serializers', 'shazamio.typehints', 'shazamio.utils']
IMPORT_CHECK = r"(?<![\w.])(?:shazamio)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SHAZAMIO_HELP = [
    "# shazamio - مكتبة shazamio للغة APL",
]

_SHAZAMIO_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _shazamio_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SHAZAMIO_CONSTS:
        return SHAZAMIO_CONSTS[word]
    if word in SHAZAMIO_FUNCS:
        return SHAZAMIO_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SHAZAMIO_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SHAZAMIO_TOKEN.sub(_shazamio_replace, text)
