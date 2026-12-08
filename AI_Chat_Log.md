# AI Use Declaration and Activity Log

## Declaration

AI assistance was used in the development and documentation of DustLab. The
student used ChatGPT and Codex to discuss requirements, understand technical
concepts, develop and revise code and documentation, troubleshoot problems,
and plan and review testing. The student made project decisions, performed
the physical connections and observed the system's behaviour.

This log summarises the interactions available while preparing it; it is not a
complete verbatim transcript. Earlier conversations, exact dates and any other
AI tools or uses must be checked and added by the student before submission.
It does not replace the required AI usage cover sheet.

## Activity log

Dates for individual interactions are not recorded here unless verified.

| Period | Tool | Purpose and request | AI contribution and review |
|---|---|---|---|
| Earlier project work; dates not recorded | ChatGPT / Codex, including AI image generation | Develop and present the initial DustLab project idea, including visual illustrations. | Helped formulate and organise the description of the idea and generated images to illustrate the proposed project. The student provided the idea and reviewed the resulting description and images. |
| Earlier project work; dates not recorded | ChatGPT / Codex | Set up a previously owned Raspberry Pi for the project, including account password and access-point settings. | Provided explanations and guidance on recovering or changing access credentials and understanding and configuring the access point. The student used the guidance while working on the device. |
| December 2026; individual dates not recorded | ChatGPT / Codex | Improve AWS data-at-rest protection and document security. | Explained EBS encryption and guided the student through creating a snapshot and replacing the root volume. The student confirmed that the new volume was encrypted and that the application ran. The earlier snapshot and original volume were not encrypted and need separate review. |
| December 2026; individual dates not recorded | ChatGPT / Codex | Formulate project documentation and translate it into English. | Helped express and organise the student's project ideas in English and improve the wording and clarity of the documentation. The student provided the ideas and reviewed the resulting text. |
| December 2026; individual dates not recorded | ChatGPT / Codex | Review AWS account and server access. | Explained security-group rules and MFA. The student restricted SSH in the instance security group to the regional EC2 Instance Connect prefix list, successfully opened a new browser terminal, and registered a TOTP MFA device in the AWS Builder ID profile. |
| December 2026; individual dates not recorded | ChatGPT / Codex | Check protected pages, data endpoints, and potential secrets. | The student confirmed that unauthenticated requests to the tested pages and measurement/dashboard endpoints require sign-in. Codex searched locally available Git history for selected secret patterns and reported no matches; this is not a complete security audit. |

