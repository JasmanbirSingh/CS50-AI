import os
import random
import re
import sys
from collections import Counter

DAMPING = 0.85
SAMPLES = 10000


def main():
    if len(sys.argv) != 2:
        sys.exit("Usage: python pagerank.py corpus")
    corpus = crawl(sys.argv[1])
    ranks = sample_pagerank(corpus, DAMPING, SAMPLES)
    print(f"PageRank Results from Sampling (n = {SAMPLES})")
    for page in sorted(ranks):
        print(f"  {page}: {ranks[page]:.4f}")
    ranks = iterate_pagerank(corpus, DAMPING)
    print(f"PageRank Results from Iteration")
    for page in sorted(ranks):
        print(f"  {page}: {ranks[page]:.4f}")


def crawl(directory):
    """
    Parse a directory of HTML pages and check for links to other pages.
    Return a dictionary where each key is a page, and values are
    a list of all other pages in the corpus that are linked to by the page.
    """
    pages = dict()

    # Extract all links from HTML files
    for filename in os.listdir(directory):
        if not filename.endswith(".html"):
            continue
        with open(os.path.join(directory, filename)) as f:
            contents = f.read()
            links = re.findall(r"<a\s+(?:[^>]*?)href=\"([^\"]*)\"", contents)
            pages[filename] = set(links) - {filename}

    # Only include links to other pages in the corpus
    for filename in pages:
        pages[filename] = set(
            link for link in pages[filename]
            if link in pages
        )

    return pages


def transition_model(corpus, page, damping_factor):
    probabilityDict = {}

    if corpus[page] == None:
        for i in corpus:
            probabilityDict.update({ i : 1 / len(corpus) })
    
    for i in corpus:
        if i in corpus[page]:
            probabilityDict.update({ i : (damping_factor / len(corpus[page]) + ((1 - damping_factor) / len(corpus)) )})
        else:
            probabilityDict.update({ i : (1 - damping_factor) / len(corpus)})
    
    return probabilityDict


def sample_pagerank(corpus, damping_factor, n):
    pagerankDict = {}
    allSamples = []

    currentPage = random.choice(list(corpus.keys()))
    
    allSamples.append(currentPage)

    for i in range(1, n):
        probDict = transition_model(corpus, currentPage, damping_factor)
        currentPage = random.choices(population=list(probDict.keys()), weights=list(probDict.values()), cum_weights=None, k=1)[0]
        allSamples.append(currentPage)

    c = Counter(allSamples)

    for i in c:
        pagerankDict.update({ i : c[i] / len(allSamples)})
    
    return pagerankDict



def iterate_pagerank(corpus, damping_factor):
    pagerankDict = {}

    for i in corpus:
        pagerankDict.update({ i : 1 / len(corpus)})
    
    noVariance = 0

    while noVariance < len(pagerankDict) - 1:
        noVariance = 0

        for i in pagerankDict:
            secondSum = 0

            for j in pagerankDict:
                if len(corpus[j]) == 0:
                    secondSum += pagerankDict[j] / len(pagerankDict)
                elif j == i or i not in corpus[j]:
                    continue
                else:
                    secondSum += pagerankDict[j] / len(corpus[j])

            newPageRankValue = ( (1 - damping_factor) / len(pagerankDict) ) + ( damping_factor * secondSum )

            if abs(pagerankDict[i] - newPageRankValue) <= 0.001:
                noVariance += 1
                continue
            else:
                pagerankDict[i] = newPageRankValue

    pageRankSum = 0

    for i in pagerankDict:
        pageRankSum += pagerankDict[i]
    
    for i in pagerankDict:
        pagerankDict[i] *= 1 / pageRankSum

    return pagerankDict


if __name__ == "__main__":
    main()
