# Alibaba's Qwen-Image-3.5 makes a case for cheaper, repeatable AI image editing

**HomeForge | AI news | December 30, 2026**

The hardest part of using AI to design a product advertisement is often the second edit, not the first image. Changing a background can also change a logo. Correcting a line of copy may subtly alter the product itself. Repeat that process enough times and the result can lose its connection to the original.

Alibaba's December 30 release of Qwen-Image-3.5 tackles that problem directly. The [Qwen team's launch announcement](https://qwen.ai/blog?id=qwen-image-3.5) introduces a single model for generating images, editing existing ones and continuing to revise them across successive requests. The company claims its consistent editing mode can preserve image details through more than 100 rounds. That is a promising demonstration, rather than a guaranteed result for every project.

## What actually changed

According to [Alibaba Cloud's model documentation](https://www.alibabacloud.com/help/en/model-studio/qwen-image-3-5), the model accepts as many as ten reference images in one request. A designer can supply a product reference, a color palette and a different scene, for example, rather than attempting to describe all three in a text prompt. Masking and brush annotations offer a way to specify the area to change. It also supports transparent image output, useful for compositing product assets and icons without an additional background-removal step.

There is an important technical limitation. The [API reference](https://www.alibabacloud.com/help/en/model-studio/qwen-image-generation-and-editing-api-reference) says consistent editing is disabled by default. It must be enabled explicitly, requires a reference image, and cannot be used at the same time as the option that forces RGBA (transparent) output. The repeated-edit demonstration should not be mistaken for a claim that every combination of features is supported.

## The price of iteration

Alibaba's [published Model Studio pricing](https://www.alibabacloud.com/help/en/model-studio/model-pricing/) lists international 1K output at $0.012 per image, compared with $0.04 for Qwen-Image-3.0-Pro. Inputs are billed separately at $0.008 per image for the new model, so a single-input, single-output 1K edit costs about $0.02 at those rates. One hundred such requests would therefore cost about $2, before other workflow costs. The 2K output rate is $0.024, with separate input charges; regional pricing varies.

The practical implication is that trying several versions need not consume the entire creative budget. But price per successful final image matters more than price per request. If users have to discard or repair many outputs, the economics can change.

## A credible competitor, not a settled winner

The [independent Image Edit Arena model page](https://arena.ai/leaderboard/image/image-edit/single-image/models/qwen-image-3.5-xom5) reports 1,481 points from 4,537 votes, placing Qwen-Image-3.5 fourth among 68 models in its December 29 snapshot. One OpenAI entry has the same displayed score. The estimated rank range spans second through sixth. This is strong evidence of competitive user preferences in single-image editing, not proof that Alibaba wins every task or that its 100-edit claim has been independently replicated.

Arena lists the model as proprietary, and the available documentation describes hosted inference. The presence of an API does not mean the weights are available for local deployment.

## What to watch in 2027

A useful next test would compare models on actual production work: take an approved asset, make several localized edits and measure how accurately the image preserves the original shape, text and branding. Review the whole chain, not just the first and final pictures. For commercial use, compare rejected generations, human review time and the data-handling terms of the service.

The broader competition is shifting from which model can make the most striking picture to which one can deliver a predictable, affordable creative workflow. Qwen-Image-3.5 gives Alibaba a credible place in that competition. Its most ambitious consistency claims still deserve independent testing.

*Sources and pricing checked December 30, 2026. Rankings and API rates can change. HomeForge has not independently run the 100-edit test.*
