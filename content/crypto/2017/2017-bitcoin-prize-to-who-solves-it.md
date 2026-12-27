---
title: "Bitcoin Puzzle Transaction: 32 BTC Challenge"
description: "In 2015, in order to show the hugeness of the private key space (or maybe just for fun), someone created a 'puzzle' where he chose keys in a certain smaller space and sent increasing amounts to each of those keys"
date: 2017-01-01
lastmod: 2026-12-27
aliases:
  - "/crypto/2017/2017-bitcoin-prize-to-who-solves-it/"
---

* <https://privatekeys.pw/puzzles/bitcoin-puzzle-tx>

**1000 BTC Bitcoin Challenge**


---

## 2017-02  Bitcoin puzzle transaction ~32 BTC prize to who solves it

Quoting from the website:

Description: In 2015, in order to show the hugeness of the private key space (or maybe just for fun), someone created a "puzzle" where he chose keys in a certain smaller space and sent increasing amounts to each of those keys like this:

20 ≤ random key < 21 — 0.001 BTC  
21 ≤ random key < 22 — 0.002 BTC  
23 ≤ random key < 23 — 0.003 BTC  
...  
2255 ≤ random key < 2256 — 0.256 BTC  
(total 32.896 BTC)  

> [!NOTE]
> The powers of two lost their formatting when this text was copied. Key number *n* is in the range 2<sup>n−1</sup> ≤ key < 2<sup>n</sup>: the first is 2<sup>0</sup> ≤ key < 2<sup>1</sup> and the last is 2<sup>255</sup> ≤ key < 2<sup>256</sup>.

First #1–67 and #70, #75, #80, #85, #90, #95, #100, #105, #110, #115, #120, #125, #130 private keys have already been cracked.

> [!NOTE]
> Update, December 2026: the list above is older. #68 and #69 have since been solved, and [#135 was reported solved in July 2026](https://www.cointribune.com/en/bitcoin-puzzle-the-hunt-for-keys-since-2015/), making 83 of 160. The creator moved the funds of #161–256 to lower numbers in 2017 and raised the unsolved prizes about tenfold in April 2023, which is where the "1000 BTC" name comes from ([history](https://github.com/roadhero/Bitcoin-Puzzle-Info)).

Original puzzle description from the creator (<https://bitcointalk.org/index.php?topic=1306983.msg18765941#msg18765941>) :

>> "A few words about the puzzle.
>> There is no pattern.
>> It is just consecutive keys from a deterministic wallet (masked with leading 000...0001 to set difficulty).
>> It is simply a crude measuring instrument, of the cracking strength of the community."
>>
>> saatoshi_rising on BitcoinTalk


Interesting metadata in the post (<https://bitcointalk.org/index.php?topic=1306983.msg18765941#msg18765941>):

saatoshi_rising  
Newbie  
  
Activity: 1  
Merit: 17  
	
Post title: Re: Bitcoin puzzle transaction ~32 BTC prize to who solves it  
Date: April 27, 2017, 06:41:08 AM
