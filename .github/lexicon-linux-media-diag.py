"""Linux bundle diagnostics (enabled only in CI by LEXICON_MEDIA_DEBUG)."""
import os

if os.environ.get("LEXICON_MEDIA_DEBUG") == "1":
    import sys
    import urllib.request
    from PIL import Image, ImageTk

    def _log(*args):
        print("LEXICON MEDIA DEBUG:", *args, file=sys.stderr, flush=True)

    def _wrap(fn, label):
        def traced(*args, **kwargs):
            try:
                result = fn(*args, **kwargs)
                _log(label, "OK")
                return result
            except Exception as exc:
                _log(label, type(exc).__name__, str(exc))
                raise
        return traced

    urllib.request.urlopen = _wrap(urllib.request.urlopen, "HTTPS")
    Image.open = _wrap(Image.open, "Pillow Image.open")
    ImageTk.PhotoImage.__init__ = _wrap(ImageTk.PhotoImage.__init__, "Pillow ImageTk.PhotoImage")
