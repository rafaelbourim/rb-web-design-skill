# Juniper Public Library

[Open the source](index.html). Download and open it in a browser; it runs offline. The library, book and times are fictional. Nothing is reserved or sent.

The design borrows the structure of a circulation slip: the book stays identifiable, branch choices appear up front, and the time options reflect the chosen branch. After selecting the longest branch label on a narrow screen, a visible **See available times** control leads to the next choice without moving focus until activated.

## Browser checks

The test selects a non-default time, opens review, changes the branch, checks that an unavailable time clears, selects a valid alternative, and confirms the updated slip. It also checks unchanged choices on review, focus during navigation, a no-JavaScript fallback, lack of network requests, and horizontal overflow at 320, 390, 768 and 1440 CSS px. See [browser results](browser-results.json), the [narrow revision capture](changed-320.png) and the [desktop opening](opening-1440.png).

```sh
python -m pip install playwright
python -m playwright install chromium
python examples/library-pickup/test.py
```

The run used Chromium in a local environment. Touch was emulated. Safari, Firefox, screen readers and physical phones were not tested. This example is a forward test on a new brief, not a controlled comparison of model performance.
