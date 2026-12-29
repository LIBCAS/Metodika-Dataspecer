# Change Propagation in Application Profile Hierarchies

An application profile is based on the vocabularies and other application profiles it profiles, such as CCMM.
A change in a profiled specification can therefore affect the profiles that use it, as well as other profiles further down the hierarchy.
For example, a change to a property's definition in a vocabulary can affect its property profile if the profile inherits that definition.

Dataspecer can compare the version of a profiled specification currently in use with a newer version and suggest related changes to the profile.
The profile maintainer then decides which proposals to accept and which changes require manual review.
Updating one profile does not automatically update all dependent profiles.

## Before propagating changes

1. Identify the profiled specification that has a new version and obtain its URL. It can be a vocabulary or an application profile.
2. Verify that the new version is available and suitable for use in your profile.
3. [Back up the project](dataspecer.md) so you can return to its previous state if necessary.

## Procedure in Dataspecer

1. In the Project Manager, expand the project containing the application profile you want to update.

    ![Starting change propagation](assets/images/pz-správce-en.webp)

2. Among the profiled specifications, find the vocabulary or application profile whose new version you want to use. For that item, click <svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="lucide lucide-rotate-cw h-4 w-4" aria-hidden="true"><path d="M21 12a9 9 0 1 1-9-9c2.52 0 4.93 1 6.74 2.74L21 8"></path><path d="M21 3v5h-5"></path></svg> **Reload data specification**.

    ![URL of the new version](assets/images/pz-správce-nové-url-en.webp)

3. Enter the URL of the new version and select **Reload and view changes**. Dataspecer displays the changes detected in the profiled specification and proposed operations for propagating them to the current project.

    ![Changes in the profiled specification](assets/images/pz-propagace-změny-en.webp)

4. Review the changes and proposed operations. These may include new classes, relationships and specializations, removals, or changes to names and definitions. For proposed additions, consider whether they belong in your profile.

    ![Proposed changes to the profile](assets/images/pz-propagace-definice-en.webp)

5. For changed values, decide whether the profile should continue inheriting the new value (**Keep inheriting**), retain the original value in the profile (**Keep old value in profile**), or mark the change for manual resolution (**Resolve manually**).
6. Confirm the selected operations with **Accept update & apply selected** and return to the Project Manager. Review any changes marked for manual resolution and adjust the profile to suit your repository's needs.
7. Check the result in the Model Editor and in the generated documentation preview. Once finished, save, back up and publish the updated specification as needed.

## Continuing through the hierarchy

If another profile uses the updated application profile, its maintainer can use the same procedure to compare the previous upstream profile with its new version.
The maintainer needs the URL of the updated profile and must review the proposed changes against the purpose of their own profile.
This process can be repeated at each level of the hierarchy.
