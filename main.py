import torch

class GPT():

  __slots__ = ('vocab')

  def __init__(self, in_feat: int, out_feat: int) -> None:
      super().__init__()

      self.decode_layers = nn.Sequential(
          nn.Linear(in_feat, out_feat),
          nn.ReLU(),
          nn.Linear(out_feat, in_feat),
          nn.ReLU(),
          nn.Linear(in_feat, out_feat),
          nn.ReLU(),
          nn.Linear(out_feat, in_feat),
          nn.ReLU(),
          nn.Linear(in_feat, out_feat),
          nn.ReLU(),
          nn.Linear(out_feat, in_feat)
        )

  def tokenize(self, text: str):

    clean_text = text.strip()
    organized_text: list = clean_text.split("")
    
    dictionary: dict = {}
    chars: dict = {}
    

    for word in organized_text:
      if word not in dictionary:
        dictionary[word] = 0
      elif word in dictionary:
        dictionary[word] += dictionary[word] + 1

    for word in organized_text:
        for letter in word:
            if letter not in chars.keys():
               chars[letter] = []
            elif letter in chars.keys():
               continue  

    for word in organized_text:
        n = 0
        for letter in word:
            if (n + 1 >= len(word)):
                continue
            chars[letter].append(word[n+1])
            n += 1

  def rope(self):
    pass

  def norm(self):
    pass

  def embed(self):
    pass

  def loss(self):
    pass

  def forward(self):
    pass
