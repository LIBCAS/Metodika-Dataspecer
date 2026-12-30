# Tool for Metadata Profile Management: Dataspecer
Dataspecer is a tool for creating, managing and visualizing semantic data specifications, i.e., vocabularies and application profiles.
Based on these, it is also possible to derive other technical artifacts, especially data schemas (XML, JSON, CSV).

## Running Dataspecer

You can try the application on the [demo instance](https://demo.dataspecer.com/).

- Anyone can test Dataspecer locally using Docker.
- Dataspecer can also be deployed on a server using Docker.

For more information about running it with Docker, see the
[Dataspecer GitHub repository](https://github.com/dataspecer/dataspecer?tab=readme-ov-file#docker-container).

## Project Manager

In the Dataspecer interface, a specification is called a project.

![Project Manager](assets/images/správce-projektů-en.webp)

The basic interface is the project manager.
Each vocabulary and each application profile is a separate project.
You can expand a project to see its internal tree structure.
The main actions for a specification are:

- <svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="lucide lucide-code h-4 w-4" aria-hidden="true"><path d="m16 18 6-6-6-6"></path><path d="m8 6-6 6 6 6"></path></svg> **Edit data structures** - for working at the data structure level and generating data schemas
- <svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="lucide lucide-shapes h-4 w-4" aria-hidden="true"><path d="M8.3 10a.7.7 0 0 1-.626-1.079L11.4 3a.7.7 0 0 1 1.198-.043L16.3 8.9a.7.7 0 0 1-.572 1.1Z"></path><rect x="3" y="14" width="7" height="7" rx="1"></rect><circle cx="17.5" cy="17.5" r="3.5"></circle></svg> **Edit vocabularies and application profiles** - for working at the data model level and with the application profile hierarchy
- <svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="lucide lucide-clipboard-check h-4 w-4" aria-hidden="true"><rect width="8" height="4" x="8" y="2" rx="1" ry="1"></rect><path d="M16 4h2a2 2 0 0 1 2 2v14a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2V6a2 2 0 0 1 2-2h2"></path><path d="m9 14 2 2 4-4"></path></svg> **Validate specification** - lists any problems found in the specification
- <svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="lucide lucide-rotate-ccw-clock lucide-history h-4 w-4" aria-hidden="true"><path d="M3 12a9 9 0 1 0 9-9 9.75 9.75 0 0 0-6.74 2.74L3 8"></path><path d="M3 3v5h5"></path><path d="M12 7v5l4 2"></path></svg> **History and change propagation** - for examining changes in the specification and managing change propagation from a new version of a profiled specification
- <svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="lucide lucide-plus h-4 w-4" aria-hidden="true"><path d="M5 12h14"></path><path d="M12 5v14"></path></svg> **Create new model** - for manually creating different types of models that are part of the project/specification. We won't need this.
- <svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="lucide lucide-ellipsis-vertical lucide-more-vertical h-4 w-4" aria-hidden="true"><circle cx="12" cy="12" r="1"></circle><circle cx="12" cy="5" r="1"></circle><circle cx="12" cy="19" r="1"></circle></svg> **Three-dot menu** - for additional actions and options

## More Project Options

![More Project Options](assets/images/další-možnosti-en.webp)

- **Export specification** downloads the specification of the created vocabulary/application profile as a zip archive for web publication, e.g., on [GitHub Pages](https://pages.github.com).
- **Show documentation (cs/en)** displays a preview of the documentation for the created specification in English or Czech, see [generated documentation](#generated-documentation).
- **Edit documentation template** Opens an HTML editor where you can edit the appearance of the template for creating documentation. It uses the [ReSpec](https://respec.org/docs/) system.
- **Profile dataspec from URL** allows adding an existing vocabulary or application profile created in Dataspecer to the current specification for profiling.
- **Controlled vocabularies** lets you identify controlled vocabularies for use in the specification.
- **Backup to file** downloads a backup of the project as a ZIP archive, which can be uploaded again to any Dataspecer instance using the **Import** button. However, before restoring a backup in an instance where the project already exists, it needs to be deleted. We recommend archiving this backup in the specification's Git repository after every major change.
- **Clone project** creates a copy of the project.
- **Rename** renames the project.
- **Edit tags** lets you edit the project's colored tags.
- **Edit data model** is used for debugging, we won't need it.
- **Delete** deletes the project.

## New Specification
To create a new specification, click the New dataspec button.
![New Project](assets/images/nový-projekt-en.webp)

And choose one of the options:
![New Specification](assets/images/průvodce-projektem-en.webp)

Both vocabulary and application profile are created in the [**model editor**](editor-modelu.md).

[**Vocabulary**](slovníky.md) is created when we need to define new concepts - classes and properties.

[**Application Profile**](aplikační-profily.md) is created when we want to specify the use of parts of other specifications in our specific context. For example, when creating a CCMM application profile for a specific domain repository.

**Data Schema** is used to create data structures directly based on existing vocabularies. We will not use this option.

## Generated Documentation
![Documentation](assets/images/dokumentace.webp)
The generated documentation uses the [ReSpec](https://respec.org/docs/) system, like common web specifications.
It contains documentation of the vocabulary or application profile, including links to individual concepts in reused vocabularies and application profiles.
It also contains appendices with machine-readable representation of the specification, possibly with technical artifacts.
The documentation is ready for web publication, e.g., on [GitHub Pages](https://pages.github.com).