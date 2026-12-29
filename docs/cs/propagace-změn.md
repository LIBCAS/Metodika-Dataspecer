# Propagace změn v hierarchiích aplikačních profilů

Aplikační profil vychází ze slovníků a jiných aplikačních profilů, které profiluje, např. CCMM.
Změna v profilované specifikaci proto může ovlivnit profily, které ji používají, a následně i další profily v hierarchii.
Například změna definice vlastnosti ve slovníku se může projevit v profilu této vlastnosti, pokud profil definici dědí.

Dataspecer dokáže porovnat používanou verzi profilované specifikace s novější verzí a nabídnout související úpravy profilu.
Správce profilu pak rozhodne, které návrhy přijme a které změny potřebují ruční posouzení.
Aktualizace jednoho profilu sama neznamená, že byly aktualizovány i všechny navazující profily.

## Před propagací změn

1. Zjistěte, která profilovaná specifikace má novou verzi, a získejte její URL. Může jít o slovník nebo o aplikační profil.
2. Ověřte, že je nová verze dostupná a vhodná pro použití ve vašem profilu.
3. [Zálohujte projekt](dataspecer.md), abyste se v případě potřeby mohli vrátit k předchozímu stavu.

## Postup v Dataspeceru

1. Ve správci projektů otevřete strukturu projektu s aplikačním profilem, který chcete aktualizovat.
    ![Zahájení propagace změn](assets/images/pz-správce-cs.webp)

2. Mezi profilovanými specifikacemi vyhledejte slovník nebo aplikační profil, jehož novou verzi chcete použít. U příslušné položky zvolte tlačítko <svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="lucide lucide-rotate-cw h-4 w-4" aria-hidden="true"><path d="M21 12a9 9 0 1 1-9-9c2.52 0 4.93 1 6.74 2.74L21 8"></path><path d="M21 3v5h-5"></path></svg> **Znovu načíst datovou specifikaci**.
    ![URL nové verze](assets/images/pz-správce-nové-url-cs.webp)

3. Zadejte URL nové verze a zvolte **Aktualizovat a zobrazit změny**. Dataspecer zobrazí zjištěné změny v profilované specifikaci a návrhy propagace změn formou operací pro aktuální projekt.
    ![Změny v profilované specifikaci](assets/images/pz-propagace-změny-cs.webp)
4. Projděte změny i navržené operace. Mohou zahrnovat například nové třídy, vztahy a specializace, odstranění nebo změny názvů a definic. U navržených přidání zvažte, zda mají být součástí vašeho profilu.
    ![Návrhy změn v profilu](assets/images/pz-propagace-definice-cs.webp)
5. U změněných hodnot rozhodněte, zda má profil nadále dědit novou hodnotu (**Zachovat dědění**), zachovat původní hodnotu ve svém profilu (**Ponechat starou hodnotu v profilu**), nebo označit změnu k ručnímu vyřešení (**Vyřešit ručně**).
6. Vybrané operace potvrďte tlačítkem **Accept update & apply selected** a vraťte se do správce projektů. Případné změny určené k ručnímu řešení následně posuďte a upravte profil podle potřeb svého repozitáře.
7. Výsledek zkontrolujte v editoru modelu a v náhledu generované dokumentace. Po dokončení aktualizovanou specifikaci podle potřeby uložte, zazálohujte a publikujte.

## Pokračování v hierarchii

Pokud aktualizovaný aplikační profil používá další profil, může jeho správce stejným postupem porovnat dosavadní výchozí profil s novou verzí.
Potřebuje k tomu URL aktualizovaného profilu; navržené změny znovu posoudí vzhledem k účelu svého profilu.
Takto lze postupovat po jednotlivých úrovních hierarchie.