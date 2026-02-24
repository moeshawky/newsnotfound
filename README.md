# NewsNotFound Article Creation 📰

This is the entire source code for NewsNotFound's article generation process. 

## What is NewsNotFound?

NewsNotFound was a news website located at https://newsnotfound.com.

We want to build the most unbiased news platform on the internet, now with a focus on **intelligence, cyber security, and OSINT related news**.

![App Screenshot](https://cdn.shopify.com/s/files/1/0673/2005/4067/files/nnfsc.jpg?v=1701863723)

Our mission is to lead the way in AI journalism by providing completely neutral and unbiased news articles that can be governed by the public.

We believe this is the key to a genuine, trustworthy and transparent news source, void of the possibility of corruption.

## Project Whitepaper

[Click here to view our whitepaper](https://newsnotfound.com/whitepaper/)


# Process Overview 🔍

The article creation process can be broken down into the following stages:

- Scrape and load headlines
- Cluster related headlines
- Choose story
- Scrape facts
- Generate brief
- Write article
- Bias checker (temporarily disabled, see NOTE)
- Format article
- Generate headline
- Structure article
- Generate cover image

**NOTE:** The bias checker has been temporarily removed as of 19/04/23. This was implemented when we used GPT-3 for generating the article, however GPT-4 seems to be much more consistent at producing unbiased articles. Using the bias checker with GPT-4 was harming the quality of the article, so it is currently pending improvements.

## Sources

See [`load_headlines.py`](https://github.com/joshwallerr/newsnotfound/blob/main/load_headlines.py) for each category's sources list.

## CRON Schedule

| Expression   | Translation                      |            Command                  |
|--------------|----------------------------------|:-----------------------------------:|
| 0 * * * *    | Every hour                       | python3 load_headlines.py           |
| 0 */6 * * *  | Every 6 hours                    | python3 app.py world                |
| 0 11 * * *   | At 11:00                         | python3 app.py science              |
| 15 */6 * * * | At minute 15 past every 6th hour | python3 app.py uk                   |
| 30 */6 * * * | At minute 30 past every 6th hour | python3 app.py us                   |
| 0 10 * * *   | At 10:00                         | python3 app.py uk_politics          |
| 15 11 * * *  | At 11:15                         | python3 app.py technology           |
| 30 16 * * *  | At 16:30                         | python3 app.py china                |
| 10 16 * * *  | At 16:10                         | python3 app.py us_politics          |
| 30 13 * * *  | At 13:30                         | python3 app.py ai                   |
| 10 15 * * *  | At 15:10                         | python3 app.py cybersecurity        |
| 0 14 * * *   | At 14:00                         | python3 app.py osint                |
| 0 15 * * *   | At 15:00                         | python3 app.py intelligence         |
| 0 16 * * *   | At 16:00                         | python3 app.py russia               |
| 0 17 * * *   | At 17:00                         | python3 app.py middle_east          |

## Countribution

Any and all contributions are welcome and massively appreciated.

Please use the [Issues](https://github.com/joshwallerr/newsnotfound/issues) tab for tracking feature requests and bugs.

We use [GitHub Discussions](https://github.com/joshwallerr/newsnotfound/discussions) for general questions and conversations about this project.

## Contact

For all enquiries, please [contact us here](https://newsnotfound.com/contact/).
