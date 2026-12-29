# Controlled Vocabularies
Dataspecer supports using [controlled vocabularies](slovník-pojmů.md#controlled-vocabularies) in application profiles.
The Controlled Vocabularies Manager identifies controlled vocabularies for use in an application profile.
In the Model Editor, controlled vocabularies are then assigned to class profiles.
Information about their use is included in generated human-readable documentation and data schemas.
The controlled vocabularies used are also part of application profile hierarchies.

To access the Controlled Vocabularies Manager, choose **Controlled vocabularies** from the three-dot menu of your application profile in the Project Manager.
![Specification's controlled vocabularies](assets/images/řízené-slovníky-správce-vstup-en.webp)

## Controlled Vocabularies Manager
![Controlled Vocabularies Manager](assets/images/řízené-slovníky-správce-seznam-en.webp)

The manager shows the controlled vocabularies currently available for use in the application profile.
You can add, edit, and delete them here.
There are two main ways to add a controlled vocabulary.
If it is registered in the Czech National Data Catalogue (NKD) or is an EU Vocabularies controlled vocabulary, use **+ Add from source** to find it.
Otherwise, use **Add by URL** and enter its details manually.

![Controlled vocabulary details](assets/images/řízené-slovníky-správce-detail-en.webp)

Enter the vocabulary's name, whether it is SKOS-based, the IRI of its `skos:ConceptScheme`, a regular expression for validating its use in data, its download URL, and its documentation URL.
These details are used in generated documentation and data schemas.

## Assigning controlled vocabularies to a class profile
Controlled vocabularies identified in the manager can then be assigned to a class profile in the Model Editor.

![Assigning a controlled vocabulary](assets/images/řízený-slovník-přiřazení-en.webp)

The controlled vocabularies assigned to a class profile specify where instances of that class must come from.
Multiple controlled vocabularies can be assigned. For each one, specify whether its entries must be used (**MUST**), at least one entry must be used (**AT LEAST ONE**), its use is recommended (**RECOMMENDED**), or it is merely mentioned as an option (**MAY**).

## Using controlled vocabularies in data structures and schemas
When a relationship in a data structure has a class profile with assigned controlled vocabularies as its value, this information is used to validate their correct use.

The presence of a controlled vocabulary is shown when adding a relationship whose value is a class profile with an assigned controlled vocabulary.

![Adding a relationship with a controlled vocabulary assigned to its value](assets/images/řízené-slovníky-datová-struktura-přidání-vazby-en.webp)

After the relationship is added to the data structure, a list icon before its name also indicates the assigned controlled vocabulary.

![Relationship with a controlled vocabulary assigned to its value](assets/images/řízené-slovníky-datová-struktura-zobrazení-en.webp)

The relationship details allow you to view and configure how the controlled vocabulary is used.

![Controlled vocabulary settings in relationship details](assets/images/řízené-slovníky-datová-struktura-detail-vazby-en.webp)

When use of values from a controlled vocabulary is set to **RECOMMENDED**, two switches let you fine-tune data validation.
**Require a value from the recommended vocabulary** determines whether the absence of a recommended value is treated as an error.
**Allow only values from the recommended vocabulary** determines whether the presence of values outside the recommended vocabulary is treated as an error.
