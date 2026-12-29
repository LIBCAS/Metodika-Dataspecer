# Řízené slovníky
V nástroji Dataspecer je implementována podpora pro použití [řízených slovníků](slovník-pojmů.md#rizene-slovniky) v aplikačních profilech.
Ve Správci řízených slovníků jsou identifikovány řízené slovníky pro použití v aplikačním profilu.
V Editoru modelu jsou pak profilům tříd řízené slovníky přiřazeny.
Následně jsou informace o použití řízených slovníků použity v generované lidsky čitelné dokumentaci, i v generovaných datových schématech.
Použité řízené slovníky jsou také součástí hierarchií aplikačních profilů.

Pro přístup do správce řízených slovníků využijte volbu **Řízené slovníky** v třítečkovém menu vašeho aplikačního profilu ve správci projektů.
![Řízené slovníky specifikace](assets/images/řízené-slovníky-správce-vstup-cs.webp)

## Správce řízených slovníků
![Správce řízených slovníků](assets/images/řízené-slovníky-správce-seznam-cs.webp)

Ve správci řízených slovníků jsou vidět aktuální řízené slovníky pro použití v daném aplikačním profilu.
Lze je zde přidávat, editovat a mazat.
Pro přidání nového řízeného slovníku jsou dvě hlavní možnosti.
Pokud je řízený slovník registrovaný v Národním katalogu dat (NKD), nebo jde o řízený slovník z EU Vocabularies, použijte tlačítko **+ Přidat ze zdroje**, a najděte požadovaný řízený slovník.
Jinak použijte tlačítko **Přidat podle URL**, a požadované údaje o řízeném slovníku vyplňte ručně.

![Údaje řízených slovníků](assets/images/řízené-slovníky-správce-detail-cs.webp)

Zde je třeba vyplnit název řízeného slovníku, zda se jedná o slovník založený na SKOS či nikoliv, IRI jeho `skos:ConceptScheme`, pro validaci použití v datech na základě regulárních výrazů tento výraz, a dále URL pro stažení řízeného slovníku a URL jeho dokumentace.
Tyto údaje budou využity v generované dokumentaci a v datových schématech.

## Přiřazení řízených slovníků profilu třídy
Řízené slovníky identifikované ve správci řízených slovníků je následně možno přiřadit profilu třídy v editoru modelu.

![Přiřazení řízeného slovníku](assets/images/řízený-slovník-přiřazení-cs.webp)

Danému profilu třídy jsou přiřazené řízené slovníky, ze kterých musí pocházet instance dané třídy.
Lze přiřadit více řízených slovníků. U každého řízeného slovníku lze určit, zda položky z něj zde být použity musí (**MUST**), musí být použita alespoň jedna (**AT LEAST ONE**), zda je použití řízeného slovníku doporučené (**RECOMMENDED**) nebo pouze zmíněno jako možnost (**MAY**).

## Použití řízených slovníků v datových strukturách a schématech
V datových strukturách tam, kde jsou jako hodnoty vazeb použity profily tříd s přiřazenými řízenými slovníky, se tato informace použije pro validaci jejich správného užití.

Informace o přítomnosti řízeného slovníku se ukazuje přímo při přidávání vazby, která má jako hodnotu profil třídy s přiřazeným řízeným slovníkem.

![Vazba s hodnotou s přiřazeným řízeným slovníkem - přidání](assets/images/řízené-slovníky-datová-struktura-přidání-vazby-cs.webp)

Po přidání této vazby do datové struktury je informace viditelná také jako ikonka seznamu před názvem vazby.

![Vazba s hodnotou s přiřazeným řízeným slovníkem - zobrazení](assets/images/řízené-slovníky-datová-struktura-zobrazení-cs.webp)

V detailu vazby pak lze vidět a nastavovat detaily práce s řízeným slovníkem.

![Vazba s hodnotou s přiřazeným řízeným slovníkem - zobrazení](assets/images/řízené-slovníky-datová-struktura-detail-vazby-cs.webp)

Pro případ, kdy je použití hodnot z řízeného slovníku nastaveno na **RECOMMENDED** jsou k dispozici dva přepínače pro ladění očekávaného chování validace dat.
Volba **Vyžadovat hodnotu z doporučeného slovníku** určuje, zda má být nepřítomnost doporučené hodnoty vyhodnocena jako chyba.
Volba **Povolit pouze hodnoty z doporučeného slovníku** určuje, zda přítomnost jiných hodnot, než těch z doporučeného řízeného slovníku, má být vyhodnoceno jako chyba.