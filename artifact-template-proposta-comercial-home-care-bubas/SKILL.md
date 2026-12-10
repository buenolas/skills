---
name: artifact-template-proposta-comercial-home-care-bubas
description: "Create a presentation using the Proposta Comercial Home Care Bubas template and its retained reference file. Use when the user selects this template, names Proposta Comercial Home Care Bubas, or explicitly invokes $artifact-template-proposta-comercial-home-care-bubas. Crie propostas comerciais personalizadas para empresas de cuidados domiciliares com a identidade visual da Bubas Software, valorização da marca do lead, apresentação do portal, investimento e chamada para ação."
---

# Proposta Comercial Home Care Bubas

Create a presentation from this template. Keep the reference file unchanged.

## Workflow

1. Read `artifact-template.json` and resolve its paths relative to this skill directory.
2. Load [@presentations](plugin://presentations@openai-primary-runtime) and invoke its reference/template workflow with the retained file.
3. Treat the user's prompt and available sources as the content input. Do not invent facts merely to fill a template slot.
4. Clone or import the reference instead of replacing its visual system with generic defaults.
5. Render and verify the finished presentation, then return the final artifact.

## Fidelity

Preserve source slides, layouts, masters, typography, geometry, images, charts, tables, and recurring slide chrome.

User instructions control requested content and explicit deviations. The retained reference controls layout and formatting where the user has not requested a change.
