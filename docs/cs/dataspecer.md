# Nástroj pro správu metadatových profilů: Dataspecer
Dataspecer je nástroj pro tvorbu, správu a vizualizaci sémantických datových specifikací, tj. slovníků a aplikačních profilů.
Na jejich základě je možné také odvozovat další technické artefakty, zejména datová schémata (XML, JSON, CSV).

## Možnosti spuštění

Aplikaci můžete vyzkoušet na [demo instanci](https://demo.dataspecer.com/).

- Kdokoli může Dataspecer otestovat lokálně pomocí Dockeru.
- Pomocí Dockeru je možné Dataspecer nasadit lokálně na serveru.

Podrobnější informace o spuštění pomocí Dockeru naleznete na
[GitHubu Dataspeceru](https://github.com/dataspecer/dataspecer?tab=readme-ov-file#docker-container).

## Správce projektů
V rozhraní Dataspecer se specifikaci říká projekt.
![Správce projektů](assets/images/správce-projektů-cs.webp)

Základním rozhraním je správce projektů.
Každý slovník a každý aplikační profil je samostatným projektem.
Projekt lze rozkliknout a vidět jeho vnitřní stromovou strukturu.
Hlavní akce na specifikaci jsou:

- <svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="lucide lucide-code h-4 w-4" aria-hidden="true"><path d="m16 18 6-6-6-6"></path><path d="m8 6-6 6 6 6"></path></svg> **Upravovat datové struktury** - pro práci na úrovni datových struktur a generování datových schémat
- <svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="lucide lucide-shapes h-4 w-4" aria-hidden="true"><path d="M8.3 10a.7.7 0 0 1-.626-1.079L11.4 3a.7.7 0 0 1 1.198-.043L16.3 8.9a.7.7 0 0 1-.572 1.1Z"></path><rect x="3" y="14" width="7" height="7" rx="1"></rect><circle cx="17.5" cy="17.5" r="3.5"></circle></svg> **Upravovat slovníky a aplikační profily** - pro práci na úrovni datového modelu a hierarchie aplikačních profilů
- <svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="lucide lucide-clipboard-check h-4 w-4" aria-hidden="true"><rect width="8" height="4" x="8" y="2" rx="1" ry="1"></rect><path d="M16 4h2a2 2 0 0 1 2 2v14a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2V6a2 2 0 0 1 2-2h2"></path><path d="m9 14 2 2 4-4"></path></svg> **Validovat specifikaci** - v případě problémů se specifikací lze vidět jejich seznam
- <svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="lucide lucide-rotate-ccw-clock lucide-history h-4 w-4" aria-hidden="true"><path d="M3 12a9 9 0 1 0 9-9 9.75 9.75 0 0 0-6.74 2.74L3 8"></path><path d="M3 3v5h5"></path><path d="M12 7v5l4 2"></path></svg> **Historie a propagace změn** - pro zkoumání změn ve specifikaci a řízení propagace změn z nové verze profilované specifikace
- <svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="lucide lucide-plus h-4 w-4" aria-hidden="true"><path d="M5 12h14"></path><path d="M12 5v14"></path></svg> **Vytvořit nový model** - pro ruční tvorbu různých druhů modelů - součástí projektu/specifikace. Nebudeme potřebovat.
- <svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="lucide lucide-ellipsis-vertical lucide-more-vertical h-4 w-4" aria-hidden="true"><circle cx="12" cy="12" r="1"></circle><circle cx="12" cy="5" r="1"></circle><circle cx="12" cy="19" r="1"></circle></svg> **Třítečkové menu** - pro další akce a možnosti

## Další akce a možnosti projektu

![Další akce a možnosti projektu](assets/images/další-možnosti-cs.webp)

- **Exportovat specifikaci** stáhne specifikaci vytvořeného slovníku/aplikačního profilu ve formě zip archivu k publikaci na webu, např. na [GitHub Pages](https://pages.github.com).
- **Zobrazit dokumentaci (cs/en)** zobrazí náhled dokumentace k vytvořené specifikaci v angličtině či češtině, viz [generovaná dokumentace](#generovana-dokumentace).
- **Upravit šablonu dokumentace** Otevře se HTML editor, kde lze editovat vzhled šablony vytvářené dokumentace. Ta využívá systém [ReSpec](https://respec.org/docs/).
- **Profilovat specifikaci z URL** umožní přidat existující slovník či aplikační profil vytvořený v Dataspeceru pro profilování do aktuální specifikace.
- **Řízené slovníky** umožňuje identifikovat řízené slovníky pro použití ve specifikaci.
- **Zálohovat do souboru** stáhne zálohu projektu ve formě ZIP archivu, který lze na libovolné Dataspecer instanci opět nahrát pomocí tlačítka **Import**. Nelze však takto nahrát zálohu na instanci, kde již importovaný projekt existuje. Tuto zálohu doporučujeme archivovat v Git repozitáři specifikace při každé větší změně.
- **Klonovat projekt** Vytvoří kopii projektu.
- **Přejmenovat** přejmenuje projekt.
- **Upravit štítky** umožňuje upravovat barevné štítky projektu.
- **Upravit data modelu** slouží pro debugování, nebudeme potřebovat.
- **Odstranit** vymaže projekt.

## Nová specifikace
Pro vytvoření nové specifikace klikneme na tlačítko Nová specifikace.
![Nový projekt](assets/images/nový-projekt-cs.webp)

A zvolíme jednu z možností:
![Nová specifikace](assets/images/průvodce-projektem-cs.webp)

Jak slovník, tak aplikační profil je tvořen v [**editoru modelu**](editor-modelu.md).

[**Slovník**](slovníky.md) vytváříme v případě, že potřebujeme definovat nové pojmy - třídy a vlastnosti.

[**Aplikační profil**](aplikační-profily.md) vytváříme, pokud chceme specifikovat použití částí jiných specifikací v našem konkrétním kontextu. Například pokud vytváříme aplikační profil CCMM pro konkrétní doménový repozitář.

**Datové schéma** slouží pro tvorbu datových struktur přímo na základě existujících slovníků. Tuto volbu nebudeme používat.

## Generovaná dokumentace
![Dokumentace](assets/images/dokumentace.webp)
Generovaná dokumentace používá systém [ReSpec](https://respec.org/docs/) tak, jako běžné webové specifikace.
Obsahuje dokumentaci slovníku či aplikačního profilu, včetně odkazů na jednotlivé koncepty v přepoužitých slovnících a aplikačních profilech.
Dále obsahuje přílohy se strojově čitelnou reprezentací specifikace, případně s technickými artefakty.
Dokumentace je připravena k publikaci na webu, např. na [GitHub Pages](https://pages.github.com).