from transformers import GPT2LMHeadModel, GPT2Tokenizer
model_name = "gpt2"
tokenizer = GPT2Tokenizer.from_pretrained(model_name)
model = GPT2LMHeadModel.from_pretrained(model_name)

tokenizer.pad_token = tokenizer.eos_token

prompt = "Once upon a time in a futuristic world,"

input_ids = tokenizer.encode(prompt, return_tensors='pt')
attention_mask = input_ids.ne(tokenizer.pad_token_id) 

output = model.generate(
    input_ids,
    attention_mask=attention_mask,
    max_length=150,
    num_return_sequences=1,
    do_sample=True,     
    temperature=0.7,   
    top_k=50,
    top_p=0.95,
    pad_token_id=tokenizer.eos_token_id
)

generated_text = tokenizer.decode(output[0], skip_special_tokens=True)
print(generated_text)
 
