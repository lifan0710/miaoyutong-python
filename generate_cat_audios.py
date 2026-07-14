import os
import django
import math
import random
import struct
import wave

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'meow_translator.settings')
django.setup()

from cat_audio.models import CatAudio

SR = 44100
MAX_AMP = 32767
MEDIA_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'media', 'cat_audios')
os.makedirs(MEDIA_DIR, exist_ok=True)


def write_wav(path, samples):
    with wave.open(path, 'wb') as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SR)
        frames = b''.join(struct.pack('<h', int(max(-MAX_AMP, min(MAX_AMP, s * MAX_AMP)))) for s in samples)
        w.writeframes(frames)


def envelope(t, duration, attack=0.1, release=0.2):
    if t < attack:
        return t / attack
    if t > duration - release:
        return max(0.0, (duration - t) / release)
    return 1.0


def gen_meow(duration, start_f=400, peak_f=900, end_f=300, vibrato=5):
    samples = []
    split = duration * 0.35
    for i in range(int(duration * SR)):
        t = i / SR
        if t < split:
            f = start_f + (peak_f - start_f) * (t / split)
        else:
            f = peak_f - (peak_f - end_f) * ((t - split) / (duration - split))
        a = envelope(t, duration, 0.1, 0.3)
        vib = vibrato * math.sin(2 * math.pi * 7 * t)
        samples.append(0.7 * math.sin(2 * math.pi * (f + vib) * t) * a)
    return samples


def gen_purr(duration):
    samples = []
    for i in range(int(duration * SR)):
        t = i / SR
        carrier = math.sin(2 * math.pi * 120 * t)
        mod = 0.55 + 0.45 * math.sin(2 * math.pi * 25 * t)
        noise = (random.random() * 2 - 1) * 0.06
        a = envelope(t, duration, 0.15, 0.25)
        samples.append((carrier * mod + noise) * 0.8 * a)
    return samples


def gen_hiss(duration):
    samples = []
    for i in range(int(duration * SR)):
        t = i / SR
        a = envelope(t, duration, 0.05, 0.3)
        samples.append((random.random() * 2 - 1) * 0.7 * a)
    return samples


def gen_chirp(duration):
    samples = []
    for i in range(int(duration * SR)):
        t = i / SR
        f = 2000 + (4500 - 2000) * (t / duration)
        a = math.sin(math.pi * t / duration)
        samples.append(0.7 * math.sin(2 * math.pi * f * t) * a)
    return samples


def gen_tired(duration):
    return gen_meow(duration, start_f=300, peak_f=500, end_f=180, vibrato=2)


def gen_greeting(duration):
    samples = []
    for i in range(int(duration * SR)):
        t = i / SR
        f = 450 + (800 - 450) * (t / duration)
        a = envelope(t, duration, 0.05, 0.1)
        samples.append(0.7 * math.sin(2 * math.pi * f * t) * a)
    return samples


def gen_coquetry(duration):
    samples = []
    for i in range(int(duration * SR)):
        t = i / SR
        f = 500 + (1000 - 500) * math.sin(math.pi * t / duration)
        a = envelope(t, duration, 0.15, 0.4)
        vib = 8 * math.sin(2 * math.pi * 6 * t)
        samples.append(0.7 * math.sin(2 * math.pi * (f + vib) * t) * a)
    return samples


def gen_scared(duration):
    samples = []
    for i in range(int(duration * SR)):
        t = i / SR
        f = 1800 + (2800 - 1800) * math.sin(math.pi * t / duration) + random.uniform(-100, 100)
        a = envelope(t, duration, 0.02, 0.25)
        samples.append(0.7 * math.sin(2 * math.pi * f * t) * a)
    return samples


AUDIO_SPECS = [
    {'name': '饿了喵~', 'category': 'need', 'duration': 1.8, 'icon': '🍖', 'desc': '模拟猫咪饥饿时的短促叫声，频率较高，节奏急促', 'gen': lambda: gen_meow(1.8, 500, 1100, 350)},
    {'name': '开心呼噜', 'category': 'emotion', 'duration': 3.0, 'icon': '😺', 'desc': '模拟猫咪满足时的低频呼噜声，节奏平缓', 'gen': lambda: gen_purr(3.0)},
    {'name': '生气哈气', 'category': 'emotion', 'duration': 1.5, 'icon': '😾', 'desc': '模拟猫咪愤怒时的嘶哈声，频率波动大', 'gen': lambda: gen_hiss(1.5)},
    {'name': '好奇叽叽', 'category': 'behavior', 'duration': 1.2, 'icon': '🔍', 'desc': '模拟猫咪看到猎物时的牙齿叽叽声', 'gen': lambda: gen_chirp(1.2)},
    {'name': '困了哦~', 'category': 'need', 'duration': 2.5, 'icon': '😴', 'desc': '模拟猫咪困倦时的低鸣声', 'gen': lambda: gen_tired(2.5)},
    {'name': '打招呼喵', 'category': 'social', 'duration': 1.0, 'icon': '👋', 'desc': '模拟猫咪打招呼时的上扬叫声', 'gen': lambda: gen_greeting(1.0)},
    {'name': '撒娇喵呜', 'category': 'social', 'duration': 2.0, 'icon': '🥰', 'desc': '模拟猫咪撒娇时的绵长叫声', 'gen': lambda: gen_coquetry(2.0)},
    {'name': '害怕尖叫', 'category': 'emotion', 'duration': 1.5, 'icon': '😨', 'desc': '模拟猫咪受惊时的高频尖叫', 'gen': lambda: gen_scared(1.5)},
]


def main():
    for spec in AUDIO_SPECS:
        obj, created = CatAudio.objects.update_or_create(
            name=spec['name'],
            defaults={
                'category': spec['category'],
                'duration': spec['duration'],
                'icon': spec['icon'],
                'description': spec['desc'],
                'is_active': True,
            }
        )
        filename = f'{obj.id}_{obj.name.replace(" ", "_").replace("~", "")}.wav'
        path = os.path.join(MEDIA_DIR, filename)
        samples = spec['gen']()
        write_wav(path, samples)
        rel_path = f'cat_audios/{filename}'
        if not obj.audio_file or obj.audio_file.name != rel_path:
            obj.audio_file.name = rel_path
            obj.save()
        print(f'{"创建" if created else "更新"}: {obj.name} -> {rel_path}')
    print('音频生成完成')


if __name__ == '__main__':
    main()
