## Temperature Adjustment in LLMs

#### This file is intended to demonstrate the change that happens to models when changing their temperature ...

I gave the model the same prompt 6 times, 3 of them were with temperature: **0**, and 3 of them were with temperature **1.7**, and top-p was 1 (all words).

> The prompt is as follows: Write a short story (100 words) about a dragon who discovers the internet.

## Observations
- For the low temperature, it repeated the same words (e.g., laptop, cat videos, and memes), and they felt repetitive overall.
- For the high temperature, I noticed something interesting, there were a little number of similar words but the articles felt different from each other, even described in different ways for similar words (e.g., the dragon creating an account/channel)

## The Reponses
I will leave the 6 responses here if you are interested to observe them.

### The first three with temperature 0:
```
1. As scales glistened in the cave's dim light, Tharros stumbled upon a glowing rectangle. Entranced, the dragon tapped a claw on the screen, unleashing a world of wonder. He devoured cat videos, marveled at memes, and even live-streamed his own fiery breath. Tharros's roar of laughter echoed through the caverns as he discovered the joys of online shopping, ordering a bulk shipment of his favorite snacks: glittering gemstones and spicy dragon peppers. The ancient beast was hooked, his fiery heart now burning with a new passion: the endless expanse of the internet.
2. As scales glistened in the cave, a curious dragon named Scorch stumbled upon a glowing portal. It was a laptop, left behind by a brave adventurer. Scorch's claws danced across the keyboard, and the internet unfolded before him. With a roar of delight, he devoured cat videos, memes, and online treasure hunts. His fiery breath warmed the screen as he scrolled through endless wonders. Enchanted, Scorch became the first dragon to go viral, his hilarious reactions and fiery comments entertaining the digital world. The dragon's love for the internet was born, and his legend would never be the same.
3. Scorch, a curious dragon, discovered a laptop in his treasure hoard. As he tapped the screen with his claw, the internet came alive. He marveled at cat videos, laughed at memes, and even ordered a pizza online. Scorch's roar of delight echoed through the cave as he scrolled through endless wonders. His fiery breath warmed the screen, and his digital footprint grew. Soon, the dragon's hilarious online antics went viral, earning him a massive following. Scorch became the internet's newest sensation, and his love for the digital world was ignited, burning brighter with each passing day.
```

### The second three with temperature 0:
```
1. In a dusty cave, a lonely dragon named Ember stumbled upon a forgotten laptop. As she booted it up, a world of wonder awaited. Ember's scales shimmered with excitement as she surfed the web, discovering cat videos, virtual realms, and online friends. She created a account, "Dragon_Ember," and shared her own fiery antics, charming the internet with her wit and charm. Soon, Ember's online fame spread, and she became the most popular dragon influencer, spreading joy and magic to all who met her in the virtual realm, forging a community that brought her out of isolation.
2. Aric, a young dragon, discovered a abandoned laptop deep within his treasure trove. As he tapped the screen, a world of wonder unfolded. He discovered YouTube, where he watched videos of dragons, learning new skills and tricks. Aric created his own channel, "DragonLife," and shared his fiery adventures, gaining a massive following. With each upload, his confidence grew, and soon he became an internet sensation. As his roar echoed through the digital realm, Aric felt a new sense of purpose, inspiring others with his courage, wit, and fiery spirit, forging a legacy that would last forever online.
3. Tharros, a ancient dragon, uncovered a mysterious device in his lair. As he touched the screen, the internet awoke. With wonder, he explored the digital realm, discovering online forums, blogs, and social media. Tharros created an account, "Dragon sage," and shared his wisdom, gained from centuries of life. His insightful posts and witty responses earned him a devoted following. The dragon's digital presence soared, as he bridged the gap between ancient mysticism and modern technology. Through the internet, Tharros forged new connections, and his legacy flourished, inspiring a new generation of dragon and human alike. Wisdom reignited.
```
