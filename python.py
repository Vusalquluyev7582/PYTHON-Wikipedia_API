"""

#& 1) Təxmini şərt

"Wikipedia Axtarış Sistemi" adında, tünd mövzuya (Dark Mode) malik funksional elə bir masaüstü tətbiq hazırlayın ki:

a) Giriş Sahəsi (Entry) və Ümumi Struktur:
# 1) Pəncərənin əsas fon rəngi tünd tonda (#1e1e24) tənzimlənməlidir.
# 2) Giriş sahəsini qruplaşdırmaq üçün "Wikipedia-da Axtar" başlıqlı, ağ şriftli (#ffffff) və tünd fonlu bir LabelFrame yerləşdirilməlidir.
# 3) Bu çərçivənin daxilində flat dizaynlı, tünd fonlu (#2d2d34), ağ şriftli və ağ kursorlu bir Giriş Sahəsi (Entry) yerləşdirilməlidir.
# 4) Tətbiq işə düşən kimi kursor birbaşa bu giriş sahəsində fokuslanmalıdır (focus_set).

b) Çoxsətirli Mətn və Sürüşdürmə Panelləri (Text & Layout):
# 1) Mətn sahəsi üçün xüsusi bir çərçivə (Frame) yaradılmalı və pəncərəni tam doldurması təmin edilməlidir (expand=True, fill=BOTH).
# 2) Gələn məlumatları göstərmək üçün fonu (#25252c), şrifti (#e0e0e0) olan və kənarlardan daxili boşluqlara (padx=10, pady=10) malik bir Text vidgeti qurulmalıdır.
# 3) Uzun məqalələrin oxunması üçün mətndə sətir keçidi bütöv sözlərlə (wrap='word') təmin edilməlidir.
# 4) Mətn sahəsinə şaquli (vertical) və üfüqi (horizontal) sürüşdürmə çubuqları (Scrollbar) tam inteqrasiya olunmalıdır.

c) Düymələr və İdarəetmə Paneli (Grid Layout):
# 1) Alt hissədə düymələrin nizamlı düzülüşü üçün ayrıca bir Frame yaradılmalı və 20 piksel şaquli boşluq (pady=20) verilməlidir.
# 2) 0-cı sətir, 0-cı sütunda göy rəngli (#007acc), ağ şriftli və üzərinə gəldikdə əl işarəsi çıxan (cursor="hand2") "Axtar" düyməsi yerləşməlidir.
# 3) 0-cı sətir, 1-ci sütunda boz rəngli (#4a4a5a), ağ şriftli və eyni kursor tipli "Təmizlə" düyməsi yerləşdirilməlidir.

d) Funksional Tələblər və Çoxdilli Axtarış Məntiqi (Fallback Logic):
# 1) "Təmizlə" düyməsinə kliklədikdə həm giriş sahəsi, həm də çoxsətirli mətn sahəsi tamamilə sıfırlanmalıdır (clear).
# 2) İstifadəçi heç bir söz daxil etmədən axtarış verərsə, mətn sahəsinə "Zəhmət olmasa bir söz daxil edin!" yazılmalıdır.
# 3) Proqram daxil edilən sözü zəncirvari try-except blokları ilə axtarmalıdır:
- İlk öncə Azərbaycan dilində (az) axtarış etməli, tapılsa mətnin əvvəlinə [ Dil: Azərbaycan ] yazaraq çıxarmalıdır.
- Azərbaycan dilində tapılmazsa (PageError və ya DisambiguationError olarsa), avtomatik Türk dilində (tr) axtarmalı və tapılsa [ Dil: Türkçe ] başlığı ilə göstərməlidir.
- Türk dilində də tapılmazsa, qlobal olaraq İngilis dilində (en) axtarmalı və [ Dil: English ] başlığı ilə təqdim etməlidir.
# 4) Əgər axtarılan söz İngilis dilində tapılsa belə çoxmənalı olarsa (DisambiguationError), istifadəçiyə dəqiqləşdirmək üçün alternativ seçimlər siyahı şəklində göstərilməlidir.
# 5) Söz üç dildə də ümumiyyətlə tapılmazsa (PageError), proqram çökməməli və ekrana "Təəssüf ki, bu söz haqqında heç bir dildə məlumat tapılmadı!" yazdırmalıdır.

"""


#^ Pip ilə xarici paketləri qurmaq üçün aşağıdakı addımları izləyə bilərsiniz:
#^ 1) Terminalı açın (Command Prompt, PowerShell, Terminal, və s.).
#^ 2) Aşağıdakı əmri daxil edin:
#* pip install wikipedia
#^  Bu əmr, wikipedia adlı xarici paketi quracaqdır. Əgər başqa bir paket qurmaq istəyirsinizsə, "wikipedia" yerinə həmin paketin adını yazın.
#^ 3) Əgər pip quraşdırılmamışsa, əvvəlcə pip-i quraşdırmalısınız. Bunu etmək üçün aşağıdakı əmri daxil edin:
#* python -m ensurepip --upgrade
#^ 4) Pip quraşdırıldıqdan sonra, yenidən pip install əmrini istifadə edərək xarici paketləri qura bilərsiniz.
#^ 5) Quraşdırılan paketin düzgün işlədiyini yoxlamaq üçün Python konsolunu açın və aşağıdakı kodu daxil edin - (terminala yox, Python konsoluna daxil edin. Yəni, bu səhifəyə daxil edin):
#* import wikipedia
#^ 6) Versiya məlumatını yoxlamaq üçün aşağıdakı əmri daxil edin:
#* pip --version
#^ 7) Quraşdırılan paketin versiyasını yoxlamaq üçün aşağıdakı əmri daxil edin:
#* pip show wikipedia
#^ 8) Quraşdırılan paketi silmək üçün aşağıdakı əmri daxil edin:
#* pip uninstall wikipedia
#* y düyməsinə basaraq təsdiqləyin.
#^ 9) Quraşdırılan paketin siyahısını görmək üçün aşağıdakı əmri daxil edin:
#* pip list 


from tkinter import *

import wikipedia

window = Tk()
window.title("Wikipedia Axtarış Sistemi")
window.configure(bg="#1e1e24")

def clear():
    my_entry.delete(0, END)
    my_text.delete(0.0, END)

def search():
    search_word = my_entry.get().strip()
    if not search_word:
        clear()
        my_text.insert(0.0, "Zəhmət olmasa bir söz daxil edin!")
        return

    try:
        wikipedia.set_lang("az")
        result = wikipedia.page(search_word)
        print(result.content)
        clear()
        my_text.insert(0.0, f"[ Dil: Azərbaycan ]\n\n{result.content}")
        return  
    except (wikipedia.exceptions.PageError, wikipedia.exceptions.DisambiguationError):
        pass 

    try:
        wikipedia.set_lang("tr")
        result = wikipedia.page(search_word)
        print(result.content)
        clear()
        my_text.insert(0.0, f"[ Dil: Türkçe ]\n\n{result.content}")
        return  
    except (wikipedia.exceptions.PageError, wikipedia.exceptions.DisambiguationError):
        pass

    try:
        wikipedia.set_lang("en")
        result = wikipedia.page(search_word)
        print(result.content)
        clear()
        my_text.insert(0.0, f"[ Dil: English ]\n\n{result.content}")
        return
    except wikipedia.exceptions.DisambiguationError as e:
        clear()
        my_text.insert(0.0, f"Zəhmət olmasa daha dəqiq yazın (İngilis dilində seçimlər):\n\n" + "\n".join(e.options))
    except wikipedia.exceptions.PageError:
        clear()
        my_text.insert(0.0, "Təəssüf ki, bu söz haqqında heç bir dildə məlumat tapılmadı!")

my_label_frame = LabelFrame(window, text=" Wikipedia-da Axtar ", fg="#ffffff", bg="#1e1e24", font=("Arial", 11, "bold"))
my_label_frame.pack(padx=20, pady=20, fill=X)

my_entry = Entry(my_label_frame, bg="#2d2d34", fg="#ffffff", insertbackground="#ffffff", font=("Arial", 13), bd=2, relief="flat")
my_entry.pack(padx=20, pady=15, fill=X)
my_entry.focus_set()

text_frame = Frame(window, bg="#1e1e24")
text_frame.pack(padx=20, fill=BOTH, expand=True)

vertical_scroll = Scrollbar(text_frame, orient='vertical')
vertical_scroll.pack(side=RIGHT, fill=Y)

horizontal_scroll = Scrollbar(text_frame, orient='horizontal')
horizontal_scroll.pack(side=BOTTOM, fill=X)

my_text = Text(text_frame, yscrollcommand=vertical_scroll.set, xscrollcommand=horizontal_scroll.set, 
               wrap='word', bg="#25252c", fg="#e0e0e0", font=("Segoe UI", 11), 
               bd=0, padx=10, pady=10, spacing1=4)
my_text.pack(fill=BOTH, expand=True)

vertical_scroll.config(command=my_text.yview)
horizontal_scroll.config(command=my_text.xview)

button_frame = Frame(window, bg="#1e1e24")
button_frame.pack(pady=20)

search_button = Button(button_frame, text='Axtar', font=("Arial", 12, "bold"), 
                       bg="#007acc", fg="#ffffff", activebackground="#005999", activeforeground="#ffffff",
                       padx=25, pady=8, bd=0, cursor="hand2")
search_button.config(command=search)
search_button.grid(row=0, column=0, padx=15)

clear_button = Button(button_frame, text='Təmizlə', font=("Arial", 12, "bold"), 
                      bg="#4a4a5a", fg="#ffffff", activebackground="#383845", activeforeground="#ffffff",
                      padx=25, pady=8, bd=0, cursor="hand2")
clear_button.config(command=clear)
clear_button.grid(row=0, column=1, padx=15)

window.mainloop()  









#! https://pypi.org/ - Python üçün müxtəlif xarici paketləri tapmaq və quraşdırmaq üçün isə bu linkə daxil ola bilərsiniz. Bu linkdə Python üçün mövcud olan müxtəlif xarici paketlərin siyahısı olacaqdır. Bu paketlərin içində istədiyiniz funksiyaları təmin edən bir paket taparaq, onu pip ilə quraşdıra bilərsiniz. Bu linkdə həmçinin hər bir paketin nə iş gördüyü və necə istifadə edildiyi haqqında məlumatlar da olacaqdır. Bu məlumatları oxuyaraq, Python üçün müxtəlif xarici paketləri daha yaxşı başa düşə və onların funksiyalarını necə istifadə edəcəyinizi öyrənə bilərsiniz.


#! https://pypi.org/project/wikipedia/ - Wikipedia paketinin rəsmi səhifəsi. Bu səhifədə Wikipedia-ın ən son versiyasını yükləyə və quraşdıra bilərsiniz. Həmçinin, burada Wikipedia-ın sənədləri, xüsusiyyətləri və istifadə qaydaları haqqında məlumatlar da mövcuddur. Bu səhifəni ziyarət edərək, Wikipedia-ın necə işlədiyini və Python ilə necə istifadə ediləcəyini daha ətraflı öyrənə bilərsiniz. 