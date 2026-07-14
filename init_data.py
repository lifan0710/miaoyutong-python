import os, django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'meow_translator.settings')
django.setup()

from cat_test.models import TestQuestion, TestOption
from cat_audio.models import CatAudio
from cat_profiles.models import CatBreed, CatColor

def init_breeds():
    breeds = [
        '英短', '美短', '布偶', '暹罗', '波斯', '缅因', '橘猫', '狸花猫',
        '三花', '奶牛猫', '德文卷毛', '苏格兰折耳', '无毛猫', '孟加拉豹猫',
        '异国短毛', '挪威森林猫', '金吉拉', '其他',
    ]
    for i, name in enumerate(breeds):
        CatBreed.objects.create(name=name, order=i)
    print(f'已创建{len(breeds)}个品种')

def init_colors():
    colors = [
        '纯白', '纯黑', '橘色/橘白', '灰色/蓝灰', '虎斑/条纹',
        '黑白/奶牛', '三花', '玳瑁', '重点色', '银渐层', '金渐层',
        '烟灰色', '奶油色', '其他',
    ]
    for i, name in enumerate(colors):
        CatColor.objects.create(name=name, order=i)
    print(f'已创建{len(colors)}种毛色')

def init_questions():
    qs = [
        ('猫咪平时最喜欢做什么？', 1, [
            ('睡觉打呼噜', 'lazy', 3), ('到处跑跳玩耍', 'active', 3),
            ('独自待在高处观察', 'independent', 3), ('粘着主人求抚摸', 'clingy', 3),]),
        ('家里来客人时，猫咪会？', 2, [
            ('躲在角落不出来', 'timid', 3), ('好奇地凑上去闻', 'active', 3),
            ('无视客人继续做自己的事', 'independent', 3), ('向客人展示领地', 'dominant', 3),]),
        ('猫咪的饭量如何？', 3, [
            ('吃一点就饱了', 'lazy', 2), ('总是很能吃', 'active', 2),
            ('定时定量很规律', 'independent', 2), ('看到主人吃就要讨食', 'clingy', 2),]),
        ('猫咪对新玩具的反应是？', 4, [
            ('看一眼就走开了', 'lazy', 2), ('兴奋地扑上去玩', 'active', 3),
            ('谨慎观察后再决定', 'timid', 2), ('把玩具当作自己的战利品', 'dominant', 2),]),
        ('猫咪睡觉时喜欢？', 5, [
            ('蜷缩成一团睡很久', 'lazy', 3), ('睡一会儿就起来活动', 'active', 2),
            ('喜欢睡在主人身边', 'clingy', 3), ('睡在高处俯瞰一切', 'dominant', 2),]),
        ('猫咪被抱起来时的反应？', 6, [
            ('挣扎着要下来', 'independent', 3), ('乖乖让抱很享受', 'clingy', 3),
            ('紧张地绷直身体', 'timid', 2), ('发出呼噜声表示开心', 'lazy', 2),]),
        ('猫咪对待其他动物的态度？', 7, [
            ('害怕躲开', 'timid', 3), ('主动挑衅打闹', 'dominant', 3),
            ('各玩各的互不干扰', 'independent', 2), ('好奇地靠近观察', 'active', 2),]),
        ('猫咪最喜欢的互动方式是？', 8, [
            ('安静地趴在主人腿上', 'clingy', 2), ('追逐逗猫棒', 'active', 2),
            ('独自玩耍不需要人陪', 'independent', 2), ('指挥主人做这做那', 'dominant', 3),]),
    ]
    for txt, order, opts in qs:
        q = TestQuestion.objects.create(question_text=txt, order=order)
        for o_text, ptype, score in opts:
            TestOption.objects.create(question=q, option_text=o_text, personality_type=ptype, score=score)
    print(f'已创建{len(qs)}道测试题')

def init_audios():
    audios = [
        ('饿了喵~', '猫咪饥饿时的短促叫声', 'need', 1.8, '🍖'),
        ('开心呼噜', '猫咪满足时的呼噜声', 'emotion', 3.0, '😺'),
        ('生气哈气', '猫咪愤怒时的嘶哈声', 'emotion', 1.5, '😾'),
        ('好奇叽叽', '猫咪看到猎物时的叽叽声', 'behavior', 1.2, '🔍'),
        ('困了哦~', '猫咪困倦时的低鸣声', 'need', 2.5, '😴'),
        ('打招呼喵', '猫咪打招呼时的上扬叫声', 'social', 1.0, '👋'),
        ('撒娇喵呜', '猫咪撒娇时的绵长叫声', 'social', 2.0, '🥰'),
        ('害怕尖叫', '猫咪受惊时的高频尖叫', 'emotion', 1.5, '😨'),
    ]
    for name, desc, cat, dur, icon in audios:
        CatAudio.objects.create(name=name, description=desc, category=cat, duration=dur, icon=icon)
    print(f'已创建{len(audios)}条猫语音频')

if __name__ == '__main__':
    if CatBreed.objects.count() == 0: init_breeds()
    if CatColor.objects.count() == 0: init_colors()
    if TestQuestion.objects.count() == 0: init_questions()
    if CatAudio.objects.count() == 0: init_audios()
    print('初始化完成')
