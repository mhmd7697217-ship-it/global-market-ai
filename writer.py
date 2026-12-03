import json
import urllib.request
from config import GOOGLE_API_KEY

def _fallback(headlines):
    if headlines:
        chosen = headlines[0]
        hook = f"من العناوين الاقتصادية المتداولة: {chosen['title']}."
        source = f"المصدر: {chosen['source']}."
    else:
        hook = "تتحرك الأسواق العالمية بتأثير الأخبار والبيانات الاقتصادية وتوقعات المستثمرين."
        source = "لم تتوفر عناوين أخبار في هذه الجولة."
    return {
        "title": "كيف نفهم أخبار الأسواق العالمية؟",
        "script": (
            f"{hook} لكن قراءة الخبر وحده لا تكفي لفهم حركة الأسواق. "
            "ينبغي النظر إلى توقيت الخبر، ومصدره، والبيانات التي تؤكده، "
            "وكيف يمكن أن يؤثر في توقعات أسعار الفائدة وقوة الدولار ومستوى المخاطر. "
            "وتذكر أن أسعار الذهب والعملات والأسهم والطاقة والأصول الرقمية قد تتغير بسرعة. "
            "لا تبنِ قراراً مالياً على عنوان واحد، وابحث دائماً عن أكثر من مصدر موثوق. "
            f"{source} هذا الفيديو للتثقيف المالي وليس توصية بالشراء أو البيع."
        ),
        "caption": "تبسيط لأخبار الأسواق العالمية #اقتصاد #الأسواق_المالية #توعية_مالية",
        "source": source
    }

def make_script(headlines):
    fallback = _fallback(headlines)
    if not GOOGLE_API_KEY:
        return fallback
    headlines_text = "\n".join(
        f"- {h['title']} (المصدر: {h['source']})" for h in headlines[:8]
    )
    prompt = f"""اكتب نصاً عربياً فصيحاً مبسطاً لفيديو تثقيفي مدته 45 إلى 60 ثانية.
استخدم العناوين التالية فقط ولا تضف أرقاماً أو وقائع غير موجودة:
{headlines_text}
كن محايداً، وضح أن العناوين لا تكفي وحدها للحكم على السوق، ولا تقدم توصية شراء أو بيع.
أعد JSON فقط بمفاتيح title وscript وcaption."""
    try:
        url = (
            "https://generativelanguage.googleapis.com/v1beta/models/"
            "gemini-2.0-flash:generateContent?key=" + GOOGLE_API_KEY
        )
        payload = {
            "contents": [{"parts": [{"text": prompt}]}],
            "generationConfig": {"temperature": 0.35, "responseMimeType": "application/json"}
        }
        req = urllib.request.Request(
            url, data=json.dumps(payload).encode(),
            headers={"Content-Type": "application/json"}
        )
        with urllib.request.urlopen(req, timeout=40) as response:
            data = json.loads(response.read())
        raw = data["candidates"][0]["content"]["parts"][0]["text"]
        result = json.loads(raw)
        if not all(result.get(k) for k in ("title", "script", "caption")):
            return fallback
        result["source"] = "العناوين مأخوذة من موجزات RSS المذكورة في المشروع."
        return result
    except Exception as exc:
        print("Gemini failed; using fallback script:", exc)
        return fallback
