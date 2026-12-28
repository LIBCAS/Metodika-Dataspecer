# Metodika pro správu metadatových profilů
Metodika pro správu metadatových profilů.

Tvořena je v nástroji [Zensical](https://zensical.org/) s nástrojem
[`zensical-i18n`](https://github.com/hsandmann/zensical-i18n), který zajišťuje
českou a anglickou verzi. Konfigurace je v `zensical.toml`.

Pro lokální vývoj je třeba:
1. Mít nainstalovaný Python alespoň 3.11, `pip` a `venv`.
2. Naklonovat repozitář `git clone git@github.com:LIBCAS/Metodika-Dataspecer.git`
3. `cd Metodika-Dataspecer`
4. Vytvořit virtuální prostředí `python3 -m venv .venv`
5. Aktivovat virtuální prostředí `source .venv/bin/activate`
6. Nainstalovat závislosti: `pip install -r requirements.txt`
7. Spustit `python tools/pdf/preview.py --lang cs` nebo `python tools/pdf/preview.py --lang en` pro náhled zvoleného jazyka včetně PDF.
8. Vytvořit obě jazykové verze: `zensical-i18n build --clean`
9. Vytvořit PDF obou jazykových verzí: `python tools/pdf/build.py`
10. Publikovat vytvořený adresář `site` do větve `gh-pages`: `ghp-import -n -p site`

Použijte `zensical-i18n`, nikoli samotný příkaz `zensical`: ten zatím
vícejazyčnou konfiguraci ignoruje. Náhled zobrazuje jeden jazyk a vyhledávání
je omezeno na aktuální jazyk. Publikace předpokládá, že GitHub Pages používá
větev `gh-pages`. Rozhraní vyhledávání je zatím pouze v angličtině.

Generování PDF vyžaduje také systémové knihovny WeasyPrintu, viz
[návod k instalaci](https://doc.courtbouillon.org/weasyprint/stable/first_steps.html#installation).
PDF se vytvářejí z hotového webu v pořadí položek navigace. Vzhled záhlaví
a zápatí lze upravit v `tools/pdf/template.html` a `tools/pdf/style.css`.
Náhled PDF vytvoří při spuštění; po změnách obsahu je nutné náhled znovu
spustit nebo znovu vytvořit PDF příkazem `python tools/pdf/build.py` po
sestavení webu. Před spuštěním dalšího náhledu nejprve ukončete ten stávající.
Při dalším sestavení webu je nutné PDF vytvořit znovu
před publikací.

# Acknowledgments

<p align="left">
  <img src="https://webcentrum.muni.cz/media/3831863/seda_eosc.png" alt="EOSC CZ Logo" height="90">
</p>

---
This project output was developed with financial contributions from the [EOSC CZ](https://www.eosc.cz/projekty/narodni-podpora-pro-eosc) initiative through the project **National Repository Platform for Research Data** (CZ.02.01.01/00/23_014/0008787) founded by Programme Johannes Amos Comenius (P JAC) of the Ministry of Education, Youth and Sports of the Czech Republic (MEYS).

---

<p align="left">
  <img src="https://webcentrum.muni.cz/media/3832168/seda_eu-msmt_eng.png" alt="EU and MŠMT Logos" height="90">
</p>
