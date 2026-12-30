# Foundation Model 
* ML model trained on generalized and unlabelled data
* Capable for performing wide variety of general tasks -
  *   Understanding language
  *   generating text and image
  *   coversing with natural language
  *   Code generation
  *   speech to text conversion
  *   Question and answering
  *   Image classification
  *   Visual comprehension
* Unique feature of FM - adaptability.
  * Traditional models were trained to perform a specific task. 
  * FM underlaying model remains same but behaviour changes according to instructions.
  * FM achieve adaptability thru (How)
    * Zero shot prompting - provide instruction without example
    * Few shot prompting - provide instructions with example
    * RAG - Supply relevant external data
    * Fine tuning - train with specific examples - model weight changed
    * Continued pretraining (CPT) -  train with domain-specific data - model weight changed
  * Why - reduce model dev cost, accelerate AI app dev, same model across business usecases, enable domain specific customization.
