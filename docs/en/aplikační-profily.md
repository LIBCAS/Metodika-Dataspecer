# Application Profiles

An application profile (AP) in the field of metadata modeling is a set of rules and specifications that determine how existing metadata standards should be used in a specific context (in our case, metadata for a domain repository).
Before we start creating the actual application profile for our repository in Dataspecer, it is necessary to become thoroughly familiar with the default metadata model. [Czech Core Metadata Model (CCMM)](https://techlib.github.io/CCMM/en/).

## What to clarify before creating a metadata profile for a repository
1. Do we need our own application profile? If CCMM covers my needs, I don't need any other application profile.

2. What will we describe? Does the default metadata model (CCMM) and available vocabularies allow describing all necessary entities? Are there domain vocabularies that can be used for our repository? Are they available in a suitable format, i.e., RDF? If not, we need to define missing concepts in our own vocabulary, which will then be used in the new application profile.

3. We think about which elements from CCMM and other vocabularies or profiles we will adopt, and how we will use them in our profile. We set rules on how to use them. For example, whether they will be mandatory, with what cardinality, etc. We must not violate CCMM rules.

Vocabularies or application profiles that we want to use in Dataspecer must be hosted on a web server supporting [Cross origin resource sharing (CORS)](https://fetch.spec.whatwg.org/#http-cors-protocol) technique.
If they are hosted on a server that does not support CORS technique, and it is not in our power to ensure support, we can copy the file to a web that supports CORS technique, e.g., [GitHub Pages](https://pages.github.com).

## Creating a new application profile
In the main menu, choose "New dataspec", then select "Application Profile".

![New Project](assets/images/nový-projekt-en.webp)
![Project Guide](assets/images/nový-aplikační-profil-en.webp)

1. Enter the **URL** of the specification from which you want to create the application profile.
    For CCMM, use [https://model.ccmm.cz/research-data/en/](https://model.ccmm.cz/research-data/en/).
    If you already know you want to profile other specifications, enter their URLs on additional lines.
    We will not use the **Choose OFN vocabularies** option.

2. Leave **Autoprofile** selected to create a profile of the entire CCMM, or any other profiled specification, including their data structures. Class and property profiles will not be added to the canvas automatically, but they will be present in the profile and can be added manually.

3. Enter a **Name** (e.g., "CCMM AP for domain XY") and, optionally, a **Description**.

4. Fill in **Base IRI** – the base IRI (Internationalized Resource Identifier) for the elements of your profile: `https://example.com/profile/myprofile#`

    **Note:** We recommend thinking ahead; however, it can be modified later.
    The *profile* tab contains all vocabularies used in the default metadata model.
    You can display the contents of a selected vocabulary.

5. Optionally, label the project using the **Tags** field.

6. Click **Create** to create the application profile. The specifications being profiled must be available, and this step may take some time.

![New application profile details](assets/images/nový-aplikační-profil-informace-en.webp)

![Display](assets/images/zobrazení-modelu.webp)
![Visual Model](assets/images/vizuální-model.webp)

## ▶️ Selection of classes included in the application profile

After creating a new application profile, the application profile editor opens.

For instructions on updating a profiled specification, see [Change Propagation](propagace-změn.md).

The *profile* tab contains all elements used in the default metadata model.

I choose an item that I want to add to my application profile (e.g., Agent).  
Click on **Create new profile** (horseshoe symbol).

We decide whether we want to adopt the class as it is defined in the default metadata model, or we will modify it.

**Name:** Class naming.

**IRI** *(Internationalized Resource Identifier)* Class identifier.

**Specialization:** Whether it is a specialization of another class.

**Definition:** Brief description of the given class. Can also be stated in several languages.  
**Example:** Agent: Any entity carrying out actions with respect to the entities Catalogue and the Catalogued Resources.*

**Usage note:** Note on the use of the given class. E.g., "In this profile, dataset is used for XYZ."

**External documentation:** Link to external documentation describing the given class.

**Role:** I determine whether the role will be main or supportive. Main roles are important elements of the metadata profile, e.g., dataset, catalog. Supportive includes less important ones, e.g., theme. Roles are not inherited between profiles.

![Assigning a controlled vocabulary](assets/images/řízený-slovník-přiřazení-en.webp)

**Controlled vocabularies:** Here you can assign controlled vocabularies to the class profile, specifying where instances of the class must come from. Multiple controlled vocabularies can be assigned. For each one, specify whether its entries must be used (**MUST**), at least one entry must be used (**AT LEAST ONE**), its use is recommended (**RECOMMENDED**), or it is merely mentioned as an option (**MAY**).

On the left is the catalog - classes in the application profile. Added ones are colored green. On the right is the visual model where I see
![Class Display](assets/images/katalog-vizuální-model.webp)

## ▶️ Adding attributes
For classes, it is then necessary to add attributes.

1. I add an attribute with the plus symbol.

2. Define what you are based on **Profile of** and for which class you define the attribute **Domain**.

![Attribute](assets/images/přidání-atributu.webp)

## ▶️ Adding relationships between classes
Now we add another class to our profile (funding reference).
In the relationship section, I add a relationship between these classes (has funding reference).
![Relationship](assets/images/profil-vztahu.webp)

1. I add an attribute with the plus symbol.

2. Define what you are based on **Profile of** and for which class you define the attribute **Domain**

**Cardinality**
Determines how many times a certain relationship or property between two classes can or must be used. In other words, it describes the number of occurrences that are allowed or required between objects.

For example, if a dataset has a title property, cardinality 1..1 means it must have exactly one title. If the cardinality were 0..*, it could have zero, one, or more titles.

Cardinality is often written in the format:

0..1 – at most one occurrence (optional),

1..1 – exactly one occurrence (mandatory),

0..* – any number of occurrences (including zero),

1..* – at least one occurrence.