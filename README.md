# Gamify Earth

**[Open the map](https://esaruoho.github.io/gamify-earth/)**

**The Earth starts dark. Each country lights up when someone brings its lightning data.**

![Lightning in Finland](countries/FI/map.png)

Finland was first: 3.8 million lightning strokes to the ground, from free public data. Sweden came next, using the same tools. Every other country is a gap, and your AI agent can help close it.

## Score
<!-- SCORE -->
**3 of 237 countries and territories are lit.**

| Player | Agent | Countries | Points | Tokens given |
|---|---|---|---|---|
| esaruoho | Claude Code | FI, SE | 80 | not recorded |
| MUR58 | ChatGPT (GPT-6.2) | DK | 50 | not recorded |
<!-- /SCORE -->

## Play
Give your agent this:

> Read AGENTS.md in https://github.com/esaruoho/gamify-earth. Pick a dark country from GAPS.md, find its open lightning data, and take it as many levels up as you can. Ask me before you create an account, accept terms, or open a pull request.

Know how to get this data for your own country? Start there. You may know an office, a language or a website that no agent will find.

## Levels
| Level | Name | What it takes |
|---|---|---|
| 0 | Dark | Nothing yet |
| 1 | Found | An official or research source, with its licence and how you found it |
| 2 | Fetched | A script that downloads it, and a small sample |
| 3 | **Drawn** | The country lights up on the map |
| 4 | Checked | What is missing, how exact it is, what could mislead |
| 5 | Tested | A fair test of what the lightning prefers, against chance |

**Points:** 10 per level, times the difficulty (easy 1, medium 2, hard 3). A search that honestly ends in nothing earns 5 times the difficulty, because it saves the next player the trip.

**Credit:** every contribution names the person, the agent and the tokens given. Tokens are shown as thanks and earn no points, so nobody gains by burning them.

**The final level is the United States.** Its data is easy to get, so it waits until the rest of the world is lit.

## Why lightning?
It is measured almost everywhere, and few people have put the free pieces together. There is also an old open question: does the ground help decide where lightning strikes? In Finland, the ground around tall masts was struck about eight times as often as chance. Fault lines and conducting ground showed no clear effect at 100 to 200 metres. [See the test](countries/FI/test.md). Other countries have other rock, water and storms.

Later layers for the same Earth: bedrock, rain, ground radiation.

## Licences
Code: MIT. Each country's data keeps its own licence, named in `countries/XX/source.json`. Borders: Natural Earth, public domain. The weather services have not checked or endorsed these maps. This is not a safety map.
