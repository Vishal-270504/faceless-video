# Metadata for all videos

Each entry: title, description, thumbnail prompt for ChatGPT (image generation, 1080x1920). ChatGPT sometimes misspells text in images. If it does, regenerate or fix the text in an image editor.

---

## 1. ux-5-states: The 5 UX states every app needs

**Title:** Your App Looks Broken Without These 5 States

**Description:**
Your app shows a blank screen, and users think it's broken, even when the code works. Every screen needs five states: loading, empty, error, offline and not found. Here's how to show each one in plain words.

#react #webdev #uxdesign #coding #shorts

**Thumbnail prompt for ChatGPT:**
> Vertical 9:16 image, 1080x1920. Near-black background. Large bold white text across the top: "BLANK SCREEN = BUG?" with "BUG?" in yellow. Centre: a flat, minimal illustration of a phone showing an empty white screen with one small grey placeholder card. Clean, high contrast, lots of negative space. No people, no logos, no real brand names, no emojis.

---

## 2. ux-details: 5 small UX details that make an app feel professional

**Title:** 5 Small UX Details That Make Your App Feel Professional

**Description:**
Two apps can do the same job, but one feels cheap and the other feels professional. The difference is small details: field-level errors, a delete confirmation, clear feedback, helper text and accessibility. Each one takes minutes to add.

#react #webdev #uxdesign #accessibility #coding #shorts

**Thumbnail prompt for ChatGPT:**
> Vertical 9:16 image, 1080x1920. Near-black background. Top: small blue label "5 DETAILS" and five short segments in a row, the first two filled. Centre: a minimal dark UI card with a delete confirmation dialog, the "Cancel" button outlined in blue and a red "Delete" button. Large bold white text below: "SMALL DETAILS." and "BIG DIFFERENCE." Flat design, crisp edges, lots of negative space. No people, no logos, no real brand names, no emojis.

---

## 3. cors-failed-to-fetch: "Failed to fetch" in React? It's probably CORS

**Title:** "Failed to fetch" in React? It's Probably CORS

**Description:**
Your login fails with "Failed to fetch," but your code looks fine. The real reason is in the browser console: CORS. Your app and your API run on different addresses, and the API has to allow your app's address. Here's how to find it and fix it.

#react #cors #webdev #debugging #coding #shorts

**Thumbnail prompt for ChatGPT:**
> Vertical 9:16 image, 1080x1920. Near-black background. Large bold white text at the top: "FAILED TO FETCH?" with "FETCH?" in red. Centre: a flat illustration of a browser window in the middle, a red blocked-arrow between two small boxes labelled "APP" and "API", and a dark console panel below with one red line of text. Clean, high contrast, lots of negative space. No people, no logos, no real brand names, no emojis.

---

## 4. react-typing-lag: Why your React app gets slow when you type

**Title:** Why Your React App Gets Slow When You Type

**Description:**
Every keystroke re-renders the whole page, including every note card. With ten notes, each letter can cost about 200 milliseconds. Here's the fix: move the form's state into its own component, memoize the cards, and keep the handlers stable. And why memo doesn't fix everything.

#react #reactjs #webdev #performance #frontend #shorts

**Thumbnail prompt for ChatGPT:**
> Vertical 9:16 image, 1080x1920. Near-black background. Large bold white text at the top: "LAGGY TYPING?" with "LAGGY" in red. Centre: a flat illustration of a text input with a cursor, and below it a grid of ten small grey cards, with a red bar at the bottom reading "200 ms per letter". Clean, high contrast, lots of negative space. No people, no logos, no real brand names, no emojis.

---

## 5. dark-mode-react: Dark mode in React in 5 minutes (done right)

**Title:** Dark Mode in React: Stop Hard-Coding Colors

**Description:**
Most broken dark modes only change the background, so the text becomes unreadable. The fix: every color comes from one place, as a CSS variable. Define the dark values once, add a toggle that remembers the choice, and use the system setting as the default.

#react #darkmode #css #webdev #frontend #shorts

**Thumbnail prompt for ChatGPT:**
> Vertical 9:16 image, 1080x1920. Near-black background. Large bold white text at the top: "DARK MODE BROKEN?" with "BROKEN?" in red. Centre: two flat mini app cards side by side, the left one black with almost invisible grey text, the right one dark with bright readable text, and a toggle switch below the right card in blue. Clean, high contrast, lots of negative space. No people, no logos, no real brand names, no emojis.

---

## 6. idor-notes-app: Your API might leak other users' data (IDOR)

**Title:** Your API Might Leak Other Users' Data (IDOR)

**Description:**
Logging in proves who you are. The server still has to check that the item belongs to you. Without that check, anyone can change a number in the URL and read or delete someone else's note. This is called an IDOR. Here's how to stop it, and why the server should return 404, not 403.

#security #api #webdev #backend #coding #shorts

**Thumbnail prompt for ChatGPT:**
> Vertical 9:16 image, 1080x1920. Near-black background. Large bold white text at the top: "ANYONE CAN READ IT" with "READ" in red. Centre: a flat browser address bar showing a URL ending in a highlighted number, with a small red lock icon and a flat note card beneath it marked "PRIVATE". Clean, high contrast, lots of negative space. No people, no logos, no real brand names, no emojis.

---

## 7. cache-invalidation: Why your API returns old data

**Title:** Why Your API Returns Old Data (Cache Invalidation)

**Description:**
You create a note, but the list doesn't show it. The API is answering from a cache that's out of date. Here's how to spot it with the X-Cache header, and how a version number in the cache key fixes it for just one user.

#backend #caching #api #webdev #coding #shorts

**Thumbnail prompt for ChatGPT:**
> Vertical 9:16 image, 1080x1920. Near-black background. Large bold white text at the top: "STILL MISSING?" with "MISSING?" in yellow. Centre: a flat list of three note rows with a fourth faint row marked with a dashed outline, beside a small badge reading "X-Cache: HIT" in red. Clean, high contrast, lots of negative space. No people, no logos, no real brand names, no emojis.

---

## 8. clean-architecture-aspnet: Clean architecture in ASP.NET Core

**Title:** Clean Architecture in ASP.NET Core: One Rule, One Place

**Description:**
Your controller checks for 5 characters while your service checks for 3, and now the rule drifts apart. Here's a clean split: the controller handles HTTP, the service holds the rules, and the repository stores data. Every write goes through the service, and switching databases changes one line.

#aspnet #dotnet #csharp #architecture #webdev #shorts

**Thumbnail prompt for ChatGPT:**
> Vertical 9:16 image, 1080x1920. Near-black background. Large bold white text at the top: "ONE RULE. ONE PLACE." with "ONE PLACE." in blue. Centre: three flat stacked boxes labelled "CONTROLLER", "SERVICE" and "REPOSITORY", with arrows between them and a dashed red bypass arrow that is crossed out. Clean, high contrast, lots of negative space. No people, no logos, no real brand names, no emojis.

---

## 9. api-pagination: Pagination in a Notes API

**Title:** Pagination in APIs: Stop Sending Every Row

**Description:**
Your notes API sends every note in one response. It works with ten notes, then the app freezes at ten thousand. Pagination sends one page at a time, with a cap on the page size and a check on the numbers. Code: https://github.com/Vishal-270504/notes-app

#api #backend #typescript #webdev #coding #shorts

**Thumbnail prompt for ChatGPT:**
> Vertical 9:16 image, 1080x1920. Near-black background. Large bold white text at the top: "TOO MUCH DATA?" with "DATA?" in yellow. Centre: a flat tall stack of thin grey rows that runs off the top of the frame, with a clean block of three rows highlighted in blue beneath it labelled "PAGE 1". Clean, high contrast, lots of negative space. No people, no logos, no real brand names, no emojis.

---

## 10. api-validation: Validation in a Notes API

**Title:** API Validation: Stop Garbage at the Door

**Description:**
Someone sends a note with no title, and your API saves it anyway. Validation checks every request before it reaches the database, and rejects bad data with a clear 400 Bad Request. Code: https://github.com/Vishal-270504/notes-app

#api #backend #validation #webdev #coding #shorts

**Thumbnail prompt for ChatGPT:**
> Vertical 9:16 image, 1080x1920. Near-black background. Large bold white text at the top: "GARBAGE IN?" with "IN?" in red. Centre: a flat door-shaped checkpoint in blue, with a red rejected box on one side and three clean green rows on the other, labelled "400". Clean, high contrast, lots of negative space. No people, no logos, no real brand names, no emojis.

---

## 11. api-rate-limiting: Rate limiting in an API

**Title:** Rate Limiting: Stop One Client Taking Down Your API

**Description:**
One script can send a thousand requests a second, and your server slows down for everyone. Rate limiting gives each client a fixed number of requests per minute. Extra requests get a 429 Too Many Requests, so the rest of your users keep working. Code: https://github.com/Vishal-270504/notes-app

#api #backend #ratelimiting #webdev #coding #shorts

**Thumbnail prompt for ChatGPT:**
> Vertical 9:16 image, 1080x1920. Near-black background. Large bold white text at the top: "429" in red with "TOO MANY" in white below it. Centre: a flat counter bar almost full in blue labelled "60 / minute", with a single red dot flying past it. Clean, high contrast, lots of negative space. No people, no logos, no real brand names, no emojis.

---

## 12. api-error-handling: Error handling in an API

**Title:** API Error Handling: One Place, One Response

**Description:**
When something breaks, your API shouldn't show a wall of stack trace to the user. One central error handler turns every failure into one response shape: a clear status code and a short message. The full details stay in the server logs. Code: https://github.com/Vishal-270504/notes-app

#api #backend #errorhandling #webdev #coding #shorts

**Thumbnail prompt for ChatGPT:**
> Vertical 9:16 image, 1080x1920. Near-black background. Large bold white text at the top: "SHOWING STACK TRACES?" with "STACK TRACES?" in red. Centre: a flat dark panel with three faint red error lines on the left, a single blue funnel in the middle, and one clean white card on the right labelled "404 Not found". Clean, high contrast, lots of negative space. No people, no logos, no real brand names, no emojis.

---

## 13. auth-authentication: Authentication: How Your API Knows Who You Are

**Title:** Authentication: How Your API Knows Who You Are

**Description:**
Before your API does anything, it has to know who is calling. Passwords are stored as hashes, a correct login returns a signed token, and a missing or invalid token gets a 401. Here's the flow in plain words.

#api #backend #authentication #webdev #coding #shorts

**Thumbnail prompt for ChatGPT:**
> Vertical 9:16 image, 1080x1920. Near-black background. Large bold white text across the top: "WHO ARE YOU?" with "YOU?" in yellow. Centre: a flat closed padlock above a small signed ticket card with a blue edge. Flat design, high contrast, lots of negative space. No people, no logos, no real brand names, no emojis.

---

## 14. auth-authorization: Authentication vs Authorization: Who Can Touch It?

**Title:** Logged In Isn't Enough: Check the Owner

**Description:**
Logging in proves who you are. It doesn't prove you may open someone else's note. Every action on user data needs an ownership check, and a request for someone else's data gets a 403.

#api #backend #authorization #security #webdev #coding #shorts

**Thumbnail prompt for ChatGPT:**
> Vertical 9:16 image, 1080x1920. Near-black background. Large bold white text across the top: "CAN YOU TOUCH IT?" with "TOUCH" in yellow. Centre: a flat door with a padlock on it and a small red tag beside it labelled "403". Flat design, high contrast, lots of negative space. No people, no logos, no real brand names, no emojis.

---

## 15. db-indexes: Why Your Query Is Slow (and How an Index Fixes It)

**Title:** Why Your Query Is Slow (Add an Index)

**Description:**
Your API can feel fast with ten rows and crawl with a hundred thousand. The database checks every row unless you tell it otherwise. You'll see how to measure a slow query, add an index, and what that index costs on writes.

#api #database #sql #webdev #coding #shorts

**Thumbnail prompt for ChatGPT:**
> Vertical 9:16 image, 1080x1920. Near-black background. Large bold white text across the top: "SLOW QUERY?" with "SLOW" in yellow. Centre: a flat open book with small index tabs along its edge, one tab highlighted blue. Flat design, high contrast, lots of negative space. No people, no logos, no real brand names, no emojis.

---

## 16. aspnet-controller-service-repo: Controller, Service, Repository in ASP.NET Core

**Title:** Controller, Service, Repository in ASP.NET Core

**Description:**
A controller that handles routing, rules and database calls is hard to change. Split it into a controller, a service and a repository, and the API behaves exactly the same from the outside. Only the structure changes.

#aspnet #dotnet #csharp #cleancode #webdev #coding #shorts

**Thumbnail prompt for ChatGPT:**
> Vertical 9:16 image, 1080x1920. Near-black background. Large bold white text across the top: "ONE CLASS DOES ALL?" with "ALL?" in yellow. Centre: three flat stacked boxes in blue, white and grey, joined by thin arrows, with the bottom box marked by a small cylinder icon. Flat design, high contrast, lots of negative space. No people, no logos, no real brand names, no emojis.

---

## 17. api-never-trust-client: Never Trust the Client: Stop Users Changing Your Data

**Title:** Never Trust the Client: Decide on the Server

**Description:**
Anyone can send any request to your API, even with your app's own tools. The server should choose the owner and the IDs, ignore what the client claims, and check ownership on every read, update and delete.

#api #backend #security #webdev #coding #shorts

**Thumbnail prompt for ChatGPT:**
> Vertical 9:16 image, 1080x1920. Near-black background. Large bold white text across the top: "NEVER TRUST" with "TRUST" in yellow. Centre: a flat bank vault door in grey with a blue keyhole, and a small red "X" card floating beside it. Flat design, high contrast, lots of negative space. No people, no logos, no real brand names, no emojis.

---

## 18. api-cache-per-user: Cache a Notes List for 60 Seconds (MISS vs HIT)

**Title:** Cache a Notes List: MISS vs HIT Explained

**Description:**
Your API answers the same question over and over. A per-user cache saves the list for 60 seconds, shows a MISS and then a HIT, and a version number clears it after every change. You trade a little freshness for speed.

#api #backend #caching #webdev #coding #shorts

**Thumbnail prompt for ChatGPT:**
> Vertical 9:16 image, 1080x1920. Near-black background. Large bold white text across the top: "MISS → HIT" with "HIT" in yellow. Centre: a flat white coffee cup on top of a stack of three blue cards, with a small clock icon beside it. Flat design, high contrast, lots of negative space. No people, no logos, no real brand names, no emojis.

---

## 19. ux-tap-targets: Your Buttons Are Too Small to Tap

**Title:** Your Buttons Are Too Small to Tap

**Description:**
You tap the tiny X and hit the wrong thing. The icon can look small, but the area that reacts to a finger has to be big. Here is the minimum size Apple and Google suggest, and how to add it without changing the look.

#uxdesign #mobile #accessibility #webdev #coding #shorts

**Thumbnail prompt for ChatGPT:**
> Vertical 9:16 image, 1080x1920. Near-black background. Large bold white text across the top: "TOO SMALL?" with "SMALL?" in yellow. Centre: a flat phone outline with one small X icon and a dashed blue square of 44 points around it. Flat design, high contrast, lots of negative space. No people, no logos, no real brand names, no emojis.

---

## 20. ux-hover-only-actions: Hover-Only Buttons Vanish on Phones

**Title:** Hover-Only Buttons Vanish on Phones

**Description:**
Edit and delete icons that appear only on hover look great on a laptop. On a phone there is no hover, so users cannot find those actions at all. Here is how to show them, and how to use hover as a bonus.

#uxdesign #mobile #webdev #frontend #coding #shorts

**Thumbnail prompt for ChatGPT:**
> Vertical 9:16 image, 1080x1920. Near-black background. Large bold white text across the top: "NO HOVER?" with "HOVER?" in yellow. Centre: a flat phone outline showing one list row with a faint, dashed trash icon that is barely visible. Flat design, high contrast, lots of negative space. No people, no logos, no real brand names, no emojis.

---

## 21. ux-thumb-zone: Put Your Main Button Where the Thumb Rests

**Title:** Put Your Main Button Where the Thumb Rests

**Description:**
Most people hold their phone in one hand, and the top corners are a stretch. Your most-used button should sit at the bottom, where the thumb already rests. Here is how to move it and what to keep up top.

#uxdesign #mobile #ios #android #webdev #shorts

**Thumbnail prompt for ChatGPT:**
> Vertical 9:16 image, 1080x1920. Near-black background. Large bold white text across the top: "THUMB REACH" with "REACH" in yellow. Centre: a flat phone outline, the bottom half shaded green and the top right corner shaded red, with one white thumb circle at the bottom. Flat design, high contrast, lots of negative space. No people, no logos, no real brand names, no emojis.

---

## 22. ux-button-labels: Stop Using OK and Cancel: Name the Action

**Title:** Stop Using OK and Cancel: Name the Action

**Description:**
A dialog that says OK and Cancel makes users guess what happens next. A button label should say the action itself, in a verb. Here are the words to swap out, and the ones to avoid.

#uxdesign #uxwriting #webdev #coding #shorts

**Thumbnail prompt for ChatGPT:**
> Vertical 9:16 image, 1080x1920. Near-black background. Large bold white text across the top: "OK? CANCEL?" with "OK?" in yellow. Centre: a flat dialog box with a question line and two buttons, one reading "Publish note" in blue and one reading "Keep private" in outline. Flat design, high contrast, lots of negative space. No people, no logos, no real brand names, no emojis.

---

## 23. ux-one-primary-button: One Loud Button Per Screen

**Title:** One Loud Button Per Screen

**Description:**
When every button on a screen looks the same, users do not know what to do first. Give each screen one primary action, make the rest quieter, and never style a delete like the main button.

#uxdesign #webdesign #ui #webdev #coding #shorts

**Thumbnail prompt for ChatGPT:**
> Vertical 9:16 image, 1080x1920. Near-black background. Large bold white text across the top: "ONE LOUD BUTTON" with "LOUD" in yellow. Centre: a flat screen outline with one large solid blue button at the bottom and two thin outlined buttons above it. Flat design, high contrast, lots of negative space. No people, no logos, no real brand names, no emojis.

---

## 24. ux-contrast: Light Grey Text Is Invisible in Sunlight

**Title:** Light Grey Text Is Invisible in Sunlight

**Description:**
Text that looks fine on a big monitor can disappear on a bright phone screen. The cause is low contrast between text and background. Here is how to measure it, what ratio to aim for, and the quick fix.

#uxdesign #accessibility #webdev #css #coding #shorts

**Thumbnail prompt for ChatGPT:**
> Vertical 9:16 image, 1080x1920. Near-black background. Large bold white text across the top: "CAN YOU READ IT?" with "READ" in yellow. Centre: a flat white card with a faint grey date line, and a small red label beside it reading "2.8 : 1". Flat design, high contrast, lots of negative space. No people, no logos, no real brand names, no emojis.

---

## 25. ux-autosave-notes: Never Make Users Save Their Notes by Hand

**Title:** Never Make Users Save Their Notes by Hand

**Description:**
A note app with only a Save button loses words when the user forgets to tap it or the phone dies. Autosave the draft after a short pause, and show a status line so users know their words are safe.

#uxdesign #notesapp #webdev #javascript #coding #shorts

**Thumbnail prompt for ChatGPT:**
> Vertical 9:16 image, 1080x1920. Near-black background. Large bold white text across the top: "LOST YOUR NOTE?" with "NOTE?" in yellow. Centre: a flat editor card with three short text lines and a green dot followed by a line reading "Saved". Flat design, high contrast, lots of negative space. No people, no logos, no real brand names, no emojis.

---

## 26. ux-optimistic-update: Like Feels Slow? Update Before the Server

**Title:** Like Feels Slow? Update Before the Server

**Description:**
A button that waits for the server feels broken, and users tap it twice. Optimistic UI updates the screen at once and sends the request in the background. If the server says no, roll back and say why.

#uxdesign #webdev #react #javascript #coding #shorts

**Thumbnail prompt for ChatGPT:**
> Vertical 9:16 image, 1080x1920. Near-black background. Large bold white text across the top: "TAP. WAIT. TAP." with "WAIT." in yellow. Centre: a flat note card with one green button labelled "Liked" and a small grey pill labelled "Syncing". Flat design, high contrast, lots of negative space. No people, no logos, no real brand names, no emojis.

---

## 27. ux-search-as-you-type: Why Your Search Sends 10 Requests

**Title:** Why Your Search Sends 10 Requests

**Description:**
Live search that calls the server on every keystroke wastes work and slows the screen. Debounce it: wait for a short pause, then search once. The box keeps focus, and the results update as the user types.

#uxdesign #webdev #javascript #search #coding #shorts

**Thumbnail prompt for ChatGPT:**
> Vertical 9:16 image, 1080x1920. Near-black background. Large bold white text across the top: "10 REQUESTS?" with "10" in yellow. Centre: a flat search bar with a row of ten small red squares below it, and a single blue bar labelled as a pause on the right. Flat design, high contrast, lots of negative space. No people, no logos, no real brand names, no emojis.

---

## 28. ux-focus-after-dialog: Close a Dialog Without Losing Your Place

**Title:** Close a Dialog Without Losing Your Place

**Description:**
After a dialog closes, the cursor jumps to the top of the page and keyboard users are lost. Move focus into the dialog when it opens, keep Tab inside it, and send focus back to the button that opened it when it closes.

#accessibility #uxdesign #webdev #frontend #coding #shorts

**Thumbnail prompt for ChatGPT:**
> Vertical 9:16 image, 1080x1920. Near-black background. Large bold white text across the top: "LOST FOCUS?" with "FOCUS?" in yellow. Centre: a flat page with three buttons, one outlined in a thick blue focus ring, and a small dialog box above them. Flat design, high contrast, lots of negative space. No people, no logos, no real brand names, no emojis.

---

## 29. fe-what-is-dom: What Is the DOM? The Page Behind Your Screen

**Level:** Beginner

**Title:** What Is the DOM? The Page Behind Your Screen

**Description:**
Your browser turns HTML into a live tree called the DOM, and JavaScript changes that tree to update the screen. This short shows what a node is, why changing the HTML file does not change the open page, and how to explore the DOM with your browser's inspect tool.

Background video: Coverr-Free-Footage on Pixabay (https://pixabay.com/videos/id-4733/), Pixabay Content License.

#frontend #webdev #javascript #beginner #coding #shorts

**Thumbnail prompt for ChatGPT:**
> Vertical 9:16 image, 1080x1920. Near-black background with a teal (#2ec4b6) accent. Large bold white text across the top: "WHAT IS THE DOM?" with "DOM?" in teal. Centre: a flat tree diagram of three small rounded boxes (html, body, button) linked by thin teal lines. Flat design, high contrast, lots of negative space. No people, no logos, no real brand names, no emojis.

---

## 30. fe-css-box-model: Why Your Box Is Bigger Than You Set (Box Model)

**Level:** Beginner

**Title:** Why Your Box Is Bigger Than You Set

**Description:**
You set a box to 300 pixels and it measures 342 on screen. The CSS box model adds padding and border to the width, and border-box fixes it with one rule. This video walks through the four layers and the math.

Background video: QuinceCreative on Pixabay (https://pixabay.com/videos/id-12919/), Pixabay Content License.

#css #frontend #webdev #beginner #coding #shorts

**Thumbnail prompt for ChatGPT:**
> Vertical 9:16 image, 1080x1920. Near-black background with an orange (#ff9f1c) accent. Large bold white text across the top: "BIGGER THAN 300?" with "300?" in orange. Centre: a flat dashed rectangle labelled "300" with a solid orange rectangle slightly larger around it, showing the extra space. Flat design, high contrast, lots of negative space. No people, no logos, no real brand names, no emojis.

---

## 31. fe-flexbox-center: Center Anything in CSS with Flexbox

**Level:** Beginner

**Title:** Center Anything in CSS with Flexbox

**Description:**
Centering a box both ways used to take hours of guessing. Flexbox does it with three properties: display flex on the parent, justify-content, and align-items. This video shows the broken margin version first, then the fix.

Background video: ArtSqb on Pixabay (https://pixabay.com/videos/id-9809/), Pixabay Content License.

#css #flexbox #frontend #webdev #beginner #shorts

**Thumbnail prompt for ChatGPT:**
> Vertical 9:16 image, 1080x1920. Near-black background with a green (#7bd389) accent. Large bold white text across the top: "CENTER IT" with "CENTER" in green. Centre: a flat dashed rectangle with one small green square exactly in its middle, with thin crosshair lines through it. Flat design, high contrast, lots of negative space. No people, no logos, no real brand names, no emojis.

---

## 32. fe-async-await: Why Your Data Says undefined (async and await)

**Level:** Intermediate

**Title:** Why Your Data Says undefined: async/await

**Description:**
You fetch data, log it, and it says undefined because your code ran before the response arrived. The fix is await, plus a check on response.ok, since a 404 still resolves. This video shows the timeline behind the bug.

Background video: cipnt on Pixabay (https://pixabay.com/videos/id-14900/), Pixabay Content License.

#javascript #async #webdev #frontend #intermediate #shorts

**Thumbnail prompt for ChatGPT:**
> Vertical 9:16 image, 1080x1920. Near-black navy background with a sky-blue (#4cc9f0) accent. Large bold white text across the top: "UNDEFINED?" with "UNDEFINED?" in sky blue. Centre: two flat horizontal timeline bars, one short (JavaScript) and one long (network), with a small sky-blue dot at the start of the short bar. Flat design, high contrast, lots of negative space. No people, no logos, no real brand names, no emojis.

---

## 33. fe-closures: JavaScript Closures in 60 Seconds

**Level:** Intermediate

**Title:** JavaScript Closures in 60 Seconds

**Description:**
A closure is a function that remembers the variables around it, even after the outer function has finished. This short builds a counter step by step, shows why the count is not reset, and shows the loop-of-buttons case that trips up beginners.

Background video: MotionVision on Pixabay (https://pixabay.com/videos/id-47712/), Pixabay Content License.

#javascript #closures #webdev #frontend #intermediate #shorts

**Thumbnail prompt for ChatGPT:**
> Vertical 9:16 image, 1080x1920. Near-black indigo background with a violet (#b388ff) accent. Large bold white text across the top: "IT REMEMBERS" with "REMEMBERS" in violet. Centre: a flat rounded box containing a small violet square labelled "count", with a dashed inner box beside it. Flat design, high contrast, lots of negative space. No people, no logos, no real brand names, no emojis.

---

## 34. fe-css-grid: Build a Page Layout with CSS Grid

**Level:** Intermediate

**Title:** Build a Page Layout with CSS Grid

**Description:**
A header, a sidebar and a main area sound simple, but fixed widths break on a phone. CSS Grid defines the whole page as rows and columns, with named areas, and stacks on mobile with one line of CSS. This short shows the overflow bug, the fix, and when to use Flexbox instead.

Background video: doktorkleinmusic on Pixabay (https://pixabay.com/videos/id-326417/), Pixabay Content License.

#css #grid #frontend #webdev #intermediate #shorts

**Thumbnail prompt for ChatGPT:**
> Vertical 9:16 image, 1080x1920. Near-black background with an amber (#ffd166) accent. Large bold white text across the top: "PAGE LAYOUT" with "LAYOUT" in amber. Centre: a flat wireframe of a web page with a wide header box on top, a narrow box on the left and a wide box on the right. Flat design, high contrast, lots of negative space. No people, no logos, no real brand names, no emojis.

---

## 35. fe-react-keys: The React Key Bug That Shows the Wrong Row

**Level:** Intermediate

**Title:** The React Key Bug That Shows the Wrong Row

**Description:**
You delete an item and the wrong row changes, or typed text jumps to another item. Using the array index as a key is the usual cause. This short shows why React matches rows by position and how a stable ID fixes it.

Background video: Coverr-Free-Footage on Pixabay (https://pixabay.com/videos/id-3180/), Pixabay Content License.

#react #javascript #webdev #frontend #intermediate #shorts

**Thumbnail prompt for ChatGPT:**
> Vertical 9:16 image, 1080x1920. Near-black background with a pink (#ff5d8f) accent. Large bold white text across the top: "WRONG ROW?" with "WRONG" in pink. Centre: a flat list of three rows, with small pink key tags on the right of each row, and the top row marked with a flat red X. Flat design, high contrast, lots of negative space. No people, no logos, no real brand names, no emojis.

---

## 36. fe-useeffect-cleanup: Stop the Leak: useEffect Cleanup Explained

**Level:** Advanced

**Title:** Stop the Leak: useEffect Cleanup Explained

**Description:**
A timer started in useEffect keeps running after the page is gone, and that is a memory leak. Return a cleanup function from the effect to clear the interval or remove the listener. This short shows the leak, the cleanup, and why React runs effects twice in development.

Background video: MattHrusc on Pixabay (https://pixabay.com/videos/id-26452/), Pixabay Content License.

#react #hooks #javascript #webdev #advanced #shorts

**Thumbnail prompt for ChatGPT:**
> Vertical 9:16 image, 1080x1920. Near-black olive background with a lime (#c6f432) accent. Large bold white text across the top: "STILL RUNNING?" with "RUNNING?" in lime. Centre: a flat rounded box showing a large lime number, with a flat line of arrows running out of it toward a small X. Flat design, high contrast, lots of negative space. No people, no logos, no real brand names, no emojis.

---

## 37. fe-web-workers: Stop Your Page Freezing with Web Workers

**Level:** Advanced

**Title:** Stop Your Page Freezing with Web Workers

**Description:**
Heavy JavaScript on the main thread freezes the page and every click waits in line. A Web Worker runs the work in a background thread and sends the result back with postMessage. This short shows the blocked thread, the worker lane, and the one thing workers cannot do: touch the DOM.

Background video: onijake on Pixabay (https://pixabay.com/videos/id-13461/), Pixabay Content License.

#javascript #webworkers #performance #webdev #advanced #shorts

**Thumbnail prompt for ChatGPT:**
> Vertical 9:16 image, 1080x1920. Near-black background with an ember (#ff7a45) accent. Large bold white text across the top: "PAGE FROZEN?" with "FROZEN?" in ember. Centre: two flat horizontal lanes, the top one fully orange and blocked, and the bottom lane split, with a clear green free area on the top. Flat design, high contrast, lots of negative space. No people, no logos, no real brand names, no emojis.

---

## 38. fe-lazy-images: Why Your Page Loads 40 Images Before Scroll

**Level:** Advanced

**Title:** Why Your Page Loads 40 Images Before Scroll

**Description:**
A page that downloads every image on open is slow on a phone, and most of those images are off screen. Add loading="lazy" to images below the fold, keep the hero eager, and set width and height so the layout does not jump. This short shows each step.

Background video: AttilaPergel on Pixabay (https://pixabay.com/videos/id-111280/), Pixabay Content License.

#webperformance #frontend #html #webdev #advanced #shorts

**Thumbnail prompt for ChatGPT:**
> Vertical 9:16 image, 1080x1920. Near-black indigo background with an indigo (#a5b4fc) accent. Large bold white text across the top: "40 IMAGES?" with "40" in indigo. Centre: a flat grid of small square tiles, the top rows solid indigo and the lower rows dashed outlines, with a dashed horizontal line marking the screen edge. Flat design, high contrast, lots of negative space. No people, no logos, no real brand names, no emojis.

---

## 39. claude-skills-what-is: Stop repeating yourself with Claude skills

**Title:** Stop Repeating Yourself: Claude Skills Explained

**Description:**
You paste the same rules into Claude every week. A Claude skill is a folder of instructions that Claude loads only when a task needs them. Here is the two-line header that makes it work, and when one is worth writing.

#claude #claudeskills #ai #productivity #shorts

**Thumbnail prompt for ChatGPT:**
> Vertical 9:16 image, 1080x1920. Near-black background. Large bold white text at the top: "REPEAT YOURSELF?" with "REPEAT" in amber. Centre: a flat illustration of a stack of three amber file cards, the top one labelled "SKILL.md" with two short lines, and a small grey chat bubble on the left. Clean, high contrast, lots of negative space. No people, no logos, no real brand names, no emojis.

---

## 40. claude-skills-vs-claude-md: Prompt, CLAUDE.md or skill?

**Title:** Prompt, CLAUDE.md or Skill? Which One to Use

**Description:**
Claude has three places for instructions, and each one loads at a different time. A chat prompt lasts one conversation, CLAUDE.md loads every session in your project, and a skill loads when its task comes up. Learn which one fits each kind of rule.

#claude #claudeskills #claudecode #ai #webdev #shorts

**Thumbnail prompt for ChatGPT:**
> Vertical 9:16 image, 1080x1920. Near-black background. Large bold white text at the top: "WHERE DO RULES GO?" with "RULES" in amber. Centre: three flat stacked panels side by side, labelled "CHAT", "CLAUDE.md" and "SKILL", the middle one highlighted in amber. Clean, high contrast, lots of negative space. No people, no logos, no real brand names, no emojis.

---

## 41. claude-mcp-what-is: MCP in 60 seconds

**Title:** MCP in 60 Seconds: The Plug for Claude's Tools

**Description:**
Claude cannot see your database or calendar by itself. MCP, the Model Context Protocol, is one standard way to connect tools to Claude. A server lists the actions it offers, and any MCP client can use them. Build one server and it works everywhere.

#claude #mcp #modelcontextprotocol #ai #webdev #shorts

**Thumbnail prompt for ChatGPT:**
> Vertical 9:16 image, 1080x1920. Near-black background. Large bold white text at the top: "MCP IS THE PLUG" with "PLUG" in green. Centre: a flat illustration of two rounded boxes, one labelled "CLIENT" and one labelled "SERVER", joined by a green connector line with a small dot in the middle. Clean, high contrast, lots of negative space. No people, no logos, no real brand names, no emojis.

---

## 42. claude-mcp-tool-call: What happens when Claude calls a tool

**Title:** What Happens When Claude Calls an MCP Tool

**Description:**
One tool call, in five steps: the server lists its tools, Claude picks one, the client sends the request, the server does the work, and Claude answers in plain words. Find out why a clear tool name and description decide whether Claude uses the right tool.

#claude #mcp #ai #llm #webdev #shorts

**Thumbnail prompt for ChatGPT:**
> Vertical 9:16 image, 1080x1920. Near-black background. Large bold white text at the top: "5 STEPS" with "5" in green. Centre: a flat vertical list of five numbered green rounded rows, each row with a small arrow pointing down to the next, the third row labelled "create_note". Clean, high contrast, lots of negative space. No people, no logos, no real brand names, no emojis.

---

## 43. claude-mcp-permissions: Check this before you add an MCP server

**Title:** Before You Add an MCP Server, Check This

**Description:**
An MCP server runs with your user rights, so a tool that deletes or sends can act for Claude. Check the tool list before you connect, give each server the smallest access it needs, and read what each tool does before you approve it. Treat every server like a new app.

#claude #mcp #security #devtools #ai #shorts

**Thumbnail prompt for ChatGPT:**
> Vertical 9:16 image, 1080x1920. Near-black background. Large bold white text at the top: "CHECK BEFORE CONNECT" with "CHECK" in green. Centre: a flat illustration of a shield-shaped checklist with three rows and a red tag on the row labelled "delete". Clean, high contrast, lots of negative space. No people, no logos, no real brand names, no emojis.

---

## 44. playwright-first-test: Your first Playwright test

**Title:** Your First Playwright Test in 60 Seconds

**Description:**
Stop clicking through the same login page after every change. Playwright opens a real browser, runs your steps, and checks what the user sees. Here is the three-step test, and how the saved trace shows you exactly where a failure happened.

#playwright #testing #webdev #qa #javascript #shorts

**Thumbnail prompt for ChatGPT:**
> Vertical 9:16 image, 1080x1920. Near-black background. Large bold white text at the top: "TEST LIKE A USER" with "USER" in teal. Centre: a flat illustration of a browser window with a teal button labelled "Log in" and a teal check mark beside the word "Welcome" below it. Clean, high contrast, lots of negative space. No people, no logos, no real brand names, no emojis.

---

## 45. playwright-locators: Why your test can't find the button

**Title:** Why Your Playwright Test Can't Find the Button

**Description:**
Tests that search by CSS class break whenever the class changes. Find elements by role and name, the way a user sees them, and your tests keep working. The same habit also catches real accessibility problems, like a button with no name.

#playwright #testing #accessibility #webdev #qa #shorts

**Thumbnail prompt for ChatGPT:**
> Vertical 9:16 image, 1080x1920. Near-black background. Large bold white text at the top: "CAN'T FIND IT?" with "FIND" in teal. Centre: a flat illustration of a teal button labelled "Save" with a dashed magnifier outline pointing at it, and a small grey label "class: btn-x9" above it. Clean, high contrast, lots of negative space. No people, no logos, no real brand names, no emojis.

---

## 46. playwright-no-sleep: Stop waiting two seconds in tests

**Title:** Stop Waiting Two Seconds in Your Tests

**Description:**
A fixed wait guesses how long the page takes, and the guess fails on slow machines. Playwright waits for each element to be ready before it clicks, and an expect check retries until the text appears. Wait for the thing you need, not for time to pass.

#playwright #testing #webdev #ci #javascript #shorts

**Thumbnail prompt for ChatGPT:**
> Vertical 9:16 image, 1080x1920. Near-black background. Large bold white text at the top: "STOP THE SLEEP" with "SLEEP" in teal. Centre: a flat illustration of a grey timer showing "2 s" with a red cross over it, and beside it a teal check mark over the word "Saved". Clean, high contrast, lots of negative space. No people, no logos, no real brand names, no emojis.

---

## 47. claude-agents-what-is: Agent vs chatbot

**Title:** AI Agent vs Chatbot: What an Agent Really Does

**Description:**
A chatbot answers once. An agent is a model in a loop: it picks a tool, reads the result, and repeats until the goal is met or it runs out of steps. Here is that loop, with a failing test as the example, and why a clear goal matters most.

#claude #aiagents #ai #llm #programming #shorts

**Thumbnail prompt for ChatGPT:**
> Vertical 9:16 image, 1080x1920. Near-black background. Large bold white text at the top: "CHATBOT OR AGENT?" with "AGENT?" in violet. Centre: a flat illustration of a violet loop arrow connecting three rounded nodes labelled "READ", "EDIT" and "RUN". Clean, high contrast, lots of negative space. No people, no logos, no real brand names, no emojis.

---

## 48. claude-subagents-context: Keep Claude's chat clean with subagents

**Title:** Keep Claude's Chat Clean with Subagents

**Description:**
A subagent gets its own fresh context window, does the messy research, and returns only a short summary. Your main thread stays focused on decisions, and several subagents can work on separate parts of a job at the same time.

#claude #subagents #aiagents #claudecode #ai #shorts

**Thumbnail prompt for ChatGPT:**
> Vertical 9:16 image, 1080x1920. Near-black background. Large bold white text at the top: "CLEAN CONTEXT" with "CLEAN" in violet. Centre: a flat illustration of one large violet panel labelled "MAIN" with a small violet panel branching off to the side labelled "SUBAGENT", and a thin arrow carrying a short summary back. Clean, high contrast, lots of negative space. No people, no logos, no real brand names, no emojis.

---

## 57. best-practice-prettier-eslint: Stop style arguments with a formatter and linter

**Title:** Stop style arguments: formatter and linter

**Description:**
Two developers, two styles, and every code change turns into a debate about spaces and quotes. Prettier formats your code the same way every time, and ESLint flags likely mistakes such as unused variables. Let the tools handle style so reviews can focus on the logic.

#javascript #codequality #codingtips #webdev #shorts

**Thumbnail prompt for ChatGPT:**
> Vertical 9:16 image, 1080x1920. Dark charcoal background with thin yellow code lines. Main text in quotes: "Let tools handle style". One central illustration: a tidy stack of two matching code blocks beside a small yellow checkmark. Flat design, high contrast, lots of negative space. No people, no logos, no real brand names, no emojis.


## 59. ts-strict-mode: Strict mode catches bugs while you type

**Title:** Strict mode: catch bugs while you type

**Description:**
Your TypeScript project compiles, but a missing value can still crash the app at runtime. Strict mode turns on the stronger checks for null, undefined and implicit any, before you run the code. Turn it on in tsconfig.json, then fix the errors one file at a time.

#typescript #javascript #codingtips #webdev #shorts

**Thumbnail prompt for ChatGPT:**
> Vertical 9:16 image, 1080x1920. Deep navy background with a soft indigo light at the top. Main text in quotes: "Catch bugs while you type". One central illustration: a small settings card with one large indigo toggle switch turned on. Flat design, high contrast, lots of negative space. No people, no logos, no real brand names, no emojis.


## 60. ts-type-safe-api: Share types between client and server

**Title:** Share types between client and server

**Description:**
Your frontend sends a note, but the backend expects a different shape, and you only find out in production. A shared type defines the shape once for both sides, so the compiler flags mismatches before users do. Types vanish at runtime, so validate incoming data too.

#typescript #api #webdev #codingtips #shorts

**Thumbnail prompt for ChatGPT:**
> Vertical 9:16 image, 1080x1920. Plain dark charcoal background with a soft rose light at the bottom. Main text in quotes: "One type, both sides". One central illustration: two matching rounded cards joined by a single rose line. Flat design, high contrast, lots of negative space. No people, no logos, no real brand names, no emojis.


## 61. rust-for-js-devs: Why the Rust compiler says no

**Title:** Why the Rust compiler says no

**Description:**
The Rust compiler refuses your code and it feels strict, but it is protecting your memory. Rust checks ownership and borrowing at compile time, so a whole class of memory bugs is caught before the program runs. A first look for JavaScript developers.

#rust #javascript #programming #codingtips #shorts

**Thumbnail prompt for ChatGPT:**
> Vertical 9:16 image, 1080x1920. Plain dark plum background with a soft fuchsia light near the top. Main text in quotes: "Why the compiler says no". One central illustration: a single rounded card with a flat fuchsia padlock shape on it. Flat design, high contrast, lots of negative space. No people, no logos, no real brand names, no emojis.




## 67. sql-inner-vs-left-join: Inner vs left join: why rows go missing

**Title:** Inner vs left join: why rows go missing

**Description:**
Your report is missing users who never placed an order, and the join type is the reason. An inner join keeps only the rows that match on both sides, while a left join keeps every row from the left table.

#sql #database #webdev #shorts

**Thumbnail prompt for ChatGPT:**
> Vertical 9:16 image, 1080x1920. Dark navy background. "INNER OR LEFT?" in large white letters. One central illustration of two overlapping table grids with one row missing from the overlap. Flat design, high contrast, lots of negative space. No people, no logos, no real brand names, no emojis.


## 68. http-status-codes: HTTP status codes: what 404 and 500 mean

**Title:** HTTP status codes: what 404 and 500 mean

**Description:**
A blank error that shows only a number like 404 gives you no clue. The first digit of an HTTP status code tells you the family, and a 4xx points at the request while a 5xx points at the server.

#http #webdev #api #shorts

**Thumbnail prompt for ChatGPT:**
> Vertical 9:16 image, 1080x1920. Dark charcoal background. "404 OR 500?" in large white letters. One central illustration of a large numbered signpost with two arrows, one labelled client and one labelled server. Flat design, high contrast, lots of negative space. No people, no logos, no real brand names, no emojis.


## 69. env-vars-keep-secrets: Keep API keys out of your code

**Title:** Keep API keys out of your code

**Description:**
You pushed an API key to a public repo, and now anyone can read it. Store secrets in environment variables, keep your .env file out of git, and rotate any key that has leaked.

#security #webdev #devtips #shorts

**Thumbnail prompt for ChatGPT:**
> Vertical 9:16 image, 1080x1920. Dark olive background. "PUSHED A KEY?" in large white letters. One central illustration of a simple padlock with a key shape through it. Flat design, high contrast, lots of negative space. No people, no logos, no real brand names, no emojis.


## 70. big-o-in-one-minute: Big O in one minute: why your code slows down

**Title:** Big O in one minute: why your code slows down

**Description:**
Two solutions both work on your laptop, but one breaks with a million users. Big O describes how the work grows as the input grows, from a single loop to a loop inside a loop.

#bigo #algorithms #programming #shorts

**Thumbnail prompt for ChatGPT:**
> Vertical 9:16 image, 1080x1920. Dark teal background. "WHAT IF 100X?" in large white letters. One central illustration of three rising bars labelled O(1), O(n) and O(n²). Flat design, high contrast, lots of negative space. No people, no logos, no real brand names, no emojis.


## 71. unit-vs-integration-test: Unit vs integration tests: why both matter

**Title:** Unit vs integration tests: why both matter

**Description:**
All your unit tests pass, yet login still breaks. A unit test checks one small function with fake inputs, while an integration test checks the parts working together, like the API and the database.

#testing #unittest #webdev #shorts

**Thumbnail prompt for ChatGPT:**
> Vertical 9:16 image, 1080x1920. Dark plum background. "ALL TESTS PASS?" in large white letters. One central illustration of one small block on the left and a chain of three connected blocks on the right. Flat design, high contrast, lots of negative space. No people, no logos, no real brand names, no emojis.


## 72. docker-image-vs-container: Docker image vs container: what is the difference

**Title:** Docker image vs container: what is the difference

**Description:**
You hear "just run the container" and do not know what that means. An image is the frozen recipe with your code and its libraries, and a container is one running copy started from that image.

#docker #devops #containers #shorts

**Thumbnail prompt for ChatGPT:**
> Vertical 9:16 image, 1080x1920. Dark navy background. "IMAGE OR CONTAINER?" in large white letters. One central illustration of a blueprint sheet beside a small house built from it. Flat design, high contrast, lots of negative space. No people, no logos, no real brand names, no emojis.


---

## 49. git-commit-save-point: Commit is a save point

**Title:** Git commit: save points you can go back to

**Description:**
You changed a file, something broke, and you cannot remember what worked. A commit stores your files at one moment with a short note, so you can return to a working version. Commit when something works and write down what you did.

#git #github #coding #shorts

**Thumbnail prompt for ChatGPT:**
> Vertical 9:16 image, 1080x1920. Dark charcoal background with faint orange horizontal lines. Main text in quotes: "SAVE POINT". One central illustration: three stacked rounded cards, the top one lit orange with a small tick mark. Flat design, high contrast, lots of negative space. No people, no logos, no real brand names, no emojis.


## 50. git-branch-try-safely: Try a risky change on a branch

**Title:** Git branch: try big changes without breaking main

**Description:**
You want to try a big change, but you fear breaking main. A branch is a separate line of work, so main stays untouched until you are happy. Create one with git switch -c, and delete it if the experiment fails.

#git #github #coding #shorts

**Thumbnail prompt for ChatGPT:**
> Vertical 9:16 image, 1080x1920. Dark charcoal background with a faint orange lane diagram. Main text in quotes: "TRY SAFELY". One central illustration: a grey horizontal main line with a short orange branch line forking off and ending in a small cross. Flat design, high contrast, lots of negative space. No people, no logos, no real brand names, no emojis.


## 51. github-pull-request-review: Get a review before you merge

**Title:** Pull request: review code before it hits main

**Description:**
Pushing straight to main can break the live site in minutes. A pull request asks others to read your changes and run the checks before they land. Open one for every change, wait for a green check and a review, then merge.

#github #git #coding #shorts

**Thumbnail prompt for ChatGPT:**
> Vertical 9:16 image, 1080x1920. Dark slate background with faint grey grid lines. Main text in quotes: "PULL REQUEST". One central illustration: a branch card sliding into a main card through a small gate with a check mark. Flat design, high contrast, lots of negative space. No people, no logos, no real brand names, no emojis.


## 52. prompt-kinds-role-example: Four details for better AI answers

**Title:** Better AI answers: role, example, format, limits

**Description:**
Vague AI answers usually come from a vague question. Four details fix most of it: a role, one example, an output format, and clear constraints. Combine them in one prompt and the answer comes back in the shape you need.

#ai #prompts #coding #shorts

**Thumbnail prompt for ChatGPT:**
> Vertical 9:16 image, 1080x1920. Dark navy background with faint sky-blue grid lines. Main text in quotes: "4 DETAILS". One central illustration: four rounded cards arranged in a two by two grid, one card lit sky blue. Flat design, high contrast, lots of negative space. No people, no logos, no real brand names, no emojis.


## 53. prompt-context-and-steps: Give context and a plan before big asks

**Title:** Big AI requests fail: give context, then a plan

**Description:**
Asking an AI to build a whole app in one message makes it guess. Give context first: what the project is, what you tried, and what you need. Then ask for a plan, wait for your OK, and take one small step at a time.

#ai #prompts #coding #shorts

**Thumbnail prompt for ChatGPT:**
> Vertical 9:16 image, 1080x1920. Dark navy background with faint sky-blue lines. Main text in quotes: "PLAN FIRST". One central illustration: a single large question mark card breaking into three small stacked step cards in sky blue. Flat design, high contrast, lots of negative space. No people, no logos, no real brand names, no emojis.


## 54. agentic-coding-loop: Let the AI agent loop, then check it

**Title:** AI agents: the loop that fixes code, and its limit

**Description:**
An AI agent plans, edits files, runs the tests, reads the errors, and repeats. It is fast, but it can say a bug is fixed when the tests still fail. Tests catch many mistakes, not all, so keep a human review at the end.

#ai #agents #coding #shorts

**Thumbnail prompt for ChatGPT:**
> Vertical 9:16 image, 1080x1920. Dark violet background with faint lavender lines. Main text in quotes: "AI AGENT". One central illustration: four rounded nodes in a loop (plan, edit, test, read) with a red warning tag. Flat design, high contrast, lots of negative space. No people, no logos, no real brand names, no emojis.


## 55. storybook-ui-catalog: Build and check UI components alone

**Title:** Storybook: see every button state, not just one

**Description:**
Checking a disabled button usually means clicking through the whole app. Storybook shows each UI component alone, in every state, so you can build and test it without the app. Each story is a saved example with its props filled in.

#storybook #react #frontend #shorts

**Thumbnail prompt for ChatGPT:**
> Vertical 9:16 image, 1080x1920. Dark plum background with faint pink grid lines. Main text in quotes: "STORYBOOK". One central illustration: three small button cards in a row, one enabled, one greyed out, one with a loading dots mark. Flat design, high contrast, lots of negative space. No people, no logos, no real brand names, no emojis.


## 56. icon-libraries-lucide: One icon package instead of drawing icons

**Title:** Icon libraries: skip drawing icons by hand

**Description:**
Drawing a search, trash, or menu icon by hand takes hours. An icon library is a package of ready-made icons that share one style. Lucide is one example: install it with npm, then import an icon by name and use it like a component.

#icons #frontend #react #shorts

**Thumbnail prompt for ChatGPT:**
> Vertical 9:16 image, 1080x1920. Dark olive background with faint lime grid lines. Main text in quotes: "ICON LIBRARY". One central illustration: three matching lime outlined square tiles, each with a simple flat symbol. Flat design, high contrast, lots of negative space. No people, no logos, no real brand names, no emojis.

## 62. ai-code-review-checklist: Check AI code: 3 things before you merge

**Title:** Check AI code: 3 things before you merge

**Description:**
AI-written code often works on the normal path and skips the failure cases, so it can look right and still break. This short shows three checks to run before you merge: edge cases, security, and the real tests. You learn that you own the code you merge, so you should be able to explain it.

#ai #coding #codereview #webdev #shorts

**Thumbnail prompt for ChatGPT:**
> Vertical 9:16 image, 1080x1920. Dark charcoal background with faint code lines. Main text in quotes: "CHECK BEFORE YOU MERGE". One central illustration: a yellow pull request card with a green merge button and a red warning mark. Flat design, high contrast, lots of negative space. No people, no logos, no real brand names, no emojis.


## 63. ai-code-debugging: Debug AI code in 4 steps

**Title:** Debug AI code in 4 steps, not a rewrite

**Description:**
When an AI fix does not work and the code gets worse, asking for a full rewrite usually makes it harder to find the cause. This short shows four steps: reproduce the bug, paste the exact error, ask for the smallest change, and keep a test. You learn to keep debugging your job, even with an AI helper.

#ai #debugging #coding #webdev #shorts

**Thumbnail prompt for ChatGPT:**
> Vertical 9:16 image, 1080x1920. Dark teal background with faint grid lines. Main text in quotes: "DEBUG, DON'T REWRITE". One central illustration: a cyan four-step ladder with a red bug at the bottom and a green check at the top. Flat design, high contrast, lots of negative space. No people, no logos, no real brand names, no emojis.


## 64. python-chatbot-own-notes: Search your notes with an AI

**Title:** Search your own notes with an AI model

**Description:**
Hundreds of notes are hard to search by eye, and a plain keyword search can miss the answer. This short shows how to send only the matching notes and your question to an AI model through its API, so it answers from your own text. You learn that the answer is only as good as the notes you keep.

#python #ai #api #productivity #shorts

**Thumbnail prompt for ChatGPT:**
> Vertical 9:16 image, 1080x1920. Dark navy background with a faint grid of small note cards. Main text in quotes: "ASK YOUR NOTES". One central illustration: a stack of indigo note cards with a magnifying lens over one card and a speech bubble with a check mark. Flat design, high contrast, lots of negative space. No people, no logos, no real brand names, no emojis.


## 65. dp-memoization-one-minute: Stop solving the same problem twice

**Title:** Stop solving the same problem twice (DP)

**Description:**
A naive recursive Fibonacci function repeats the same small calls again and again, so it gets very slow. This short explains memoization: save each answer the first time and look it up after that. You learn the one rule to spot dynamic programming problems: if the same sub-problem keeps coming back, save its answer.

#dynamicprogramming #python #algorithms #coding #shorts

**Thumbnail prompt for ChatGPT:**
> Vertical 9:16 image, 1080x1920. Dark navy background with a faint grid of number boxes. Main text in quotes: "SAVE THE ANSWER". One central illustration: a small tree of blue boxes with two boxes marked in red and a blue lookup arrow pointing to a saved box. Flat design, high contrast, lots of negative space. No people, no logos, no real brand names, no emojis.


## 66. dp-climbing-stairs: Count the ways up ten steps

**Title:** Count the ways up 10 steps (answer: 89)

**Description:**
Many dynamic programming questions look hard until you find the rule. Here, the ways to reach a step are the ways to reach the two steps below it, added together, so you fill a table from the bottom. You learn to find the rule first, then fill the table, and that ten steps give 89 ways.

#dynamicprogramming #algorithms #python #coding #shorts

**Thumbnail prompt for ChatGPT:**
> Vertical 9:16 image, 1080x1920. Dark plum background with faint step lines. Main text in quotes: "10 STEPS. HOW MANY WAYS?". One central illustration: a staircase of ten plum blocks rising to a fuchsia top block, with small number labels 1, 2, 3, 5 along the steps. Flat design, high contrast, lots of negative space. No people, no logos, no real brand names, no emojis.

## 73. rest-vs-graphql: REST vs GraphQL: pick the tool for the screen

**Title:** REST vs GraphQL: pick the tool for the screen

**Description:**
Your screen needs one user and their last three orders, and it makes four requests. This short compares REST's one URL per resource with GraphQL's single endpoint, where the client asks for exactly the fields it needs. You learn the trade-off: REST is easy to cache, GraphQL is flexible for complex screens.

#api #rest #graphql #webdev #shorts

**Thumbnail prompt for ChatGPT:**
> Vertical 9:16 image, 1080x1920. Deep indigo background. "REST or GraphQL?" in large bold white letters. Two simple road signs, one with a single arrow and one with a branching fork. Flat design, high contrast, lots of negative space. No people, no logos, no real brand names, no emojis.


## 74. cdn-what-it-does: What a CDN does (and what it does not)

**Title:** What a CDN does (and what it does not)

**Description:**
Your site loads fast in one city and slowly in another country, and a faster server will not fix that. A CDN is a set of servers around the world that keep copies of your static files close to each user. You learn that a CDN shortens the trip for files but does not make your code faster, and that cache rules can show old files after a deploy.

#webdev #cdn #performance #frontend #shorts

**Thumbnail prompt for ChatGPT:**
> Vertical 9:16 image, 1080x1920. Dark teal background. "A CDN is not a faster server" in large bold white letters. One central illustration of a single server in the middle with short arrows reaching out to small globes around it. Flat design, high contrast, lots of negative space. No people, no logos, no real brand names, no emojis.


## 75. regex-match-a-pattern: Regex in 60 seconds: match a pattern, not a word

**Title:** Regex in 60 seconds: match a pattern, not a word

**Description:**
You want to check whether some text looks like an email, and a long chain of if statements is not the answer. A regular expression is a pattern that describes text, and symbols like a dot, plus and square brackets do the work. You learn the basics with one example and the rule to remember: test a pattern before you trust it.

#regex #javascript #programming #coding #shorts

**Thumbnail prompt for ChatGPT:**
> Vertical 9:16 image, 1080x1920. Dark charcoal background. "Match a pattern, not a word" in large bold white letters. One central illustration of a small row of text characters with a bright yellow highlight box drawn around a group of digits. Flat design, high contrast, lots of negative space. No people, no logos, no real brand names, no emojis.


## 76. websockets-vs-polling: Polling vs WebSockets: when live data is worth it

**Title:** Polling vs WebSockets: when live data is worth it

**Description:**
Your chat app refreshes every two seconds and still feels late. This short compares polling, long polling and WebSockets, and explains how each one asks the server for new data. You learn to match the tool to how often the data changes: WebSockets for chat or live scores, plain polling for a dashboard that refreshes once a minute.

#websockets #webdev #realtime #javascript #shorts

**Thumbnail prompt for ChatGPT:**
> Vertical 9:16 image, 1080x1920. Dark plum background. "Do you need live updates?" in large bold white letters. One central illustration of two dots joined by a single open line with arrows going both ways. Flat design, high contrast, lots of negative space. No people, no logos, no real brand names, no emojis.


## 77. feature-flags-in-one-minute: Feature flags: ship the code, release later

**Title:** Feature flags: ship the code, release later

**Description:**
You ship a big change on Friday and nobody can turn it off without a new deploy. A feature flag is a switch in code or config that turns a feature on or off without deploying. You learn to roll it out in stages, switch it off in seconds if something breaks, and remove the flag once the feature is stable.

#featureflags #devops #webdev #release #shorts

**Thumbnail prompt for ChatGPT:**
> Vertical 9:16 image, 1080x1920. Dark navy background. "Ship now, release later" in large bold white letters. One central illustration of a single large toggle switch in the on position. Flat design, high contrast, lots of negative space. No people, no logos, no real brand names, no emojis.


## 78. react-error-boundary: React error boundary: stop the blank page

**Title:** React error boundary: stop the blank page

**Description:**
One component throws an error and your whole React page goes blank. An error boundary is a component that catches errors from the components below it and shows a fallback with a retry button instead. You learn to wrap the risky parts like a chart, and that error boundaries do not catch errors in event handlers or async code.

#react #reactjs #frontend #javascript #shorts

**Thumbnail prompt for ChatGPT:**
> Vertical 9:16 image, 1080x1920. Dark violet background. "Isolate the broken part" in large bold white letters. One central illustration of a small page layout with one tile cracked and a fallback card with a button in its place. Flat design, high contrast, lots of negative space. No people, no logos, no real brand names, no emojis.


## 79. github-repos-for-developers: 4 GitHub repos every developer should know

**Title:** 4 GitHub repos every developer should know

**Description:**
A GitHub account is also a free library. This video walks through four public repositories: a full web development course, a list of free public APIs to practise with, a study plan for software interviews, and a list of free programming books. The viewer learns how to use a repo as a teacher: read the README, fork it and change one thing.

#github #developers #coding #learntocode #shorts

**Thumbnail prompt for ChatGPT:**
> Vertical 9:16 image, 1080x1920. Near-black background. "4 free repos" in large bold white letters. One central illustration of four stacked repository cards, each with a small folder icon and a number, the top one highlighted in coral. Flat design, high contrast, lots of negative space. No people, no logos, no real brand names, no emojis.

## 80. ai-ml-explained: AI vs machine learning vs deep learning

**Title:** AI vs machine learning vs deep learning

**Description:**
AI, machine learning and deep learning are not the same thing. AI is the goal, machine learning is a way to reach it by learning from examples, and deep learning is machine learning with many layers. The viewer learns a simple test: did a person write the rules, or did the system learn them from data?

#ai #machinelearning #deeplearning #programming #shorts

**Thumbnail prompt for ChatGPT:**
> Vertical 9:16 image, 1080x1920. Off-white background. "AI or ML?" in large bold black letters. One central illustration of three nested rounded rectangles, the outer one labelled AI, the middle one machine learning, the inner one deep learning, with the inner one in coral. Flat design, high contrast, lots of negative space. No people, no logos, no real brand names, no emojis.

## 81. ai-models-explained: What is an AI model? Weights explained

**Title:** What is an AI model? Weights explained

**Description:**
An AI model is not a program with hidden logic. It is a file of learned numbers called weights, and running it means predicting the next word again and again. The viewer learns why bigger models need more memory and time, and what to check when picking one: the task, the size and the cost to run.

#ai #aimodels #llm #machinelearning #shorts

**Thumbnail prompt for ChatGPT:**
> Vertical 9:16 image, 1080x1920. Near-black background. "Just numbers" in large bold white letters. One central illustration of a grid of small numbers in a rounded card, with a few values highlighted in coral. Flat design, high contrast, lots of negative space. No people, no logos, no real brand names, no emojis.

## 82. typescript-vs-javascript: TypeScript vs JavaScript: when to switch

**Title:** TypeScript vs JavaScript: when to switch

**Description:**
JavaScript runs your web pages but is loose: a number can silently become text until the app breaks for a user. TypeScript adds types and warns you in the editor, then compiles to plain JavaScript. The viewer learns when a tiny script is fine in JavaScript and when a growing project with a team should use TypeScript.

#typescript #javascript #webdev #programming #shorts

**Thumbnail prompt for ChatGPT:**
> Vertical 9:16 image, 1080x1920. Near-black background. "JS or TS?" in large bold white letters. One central illustration of two stacked cards, the top one labelled JS in grey and the bottom one labelled TS in coral with a red underline on a small code line. Flat design, high contrast, lots of negative space. No people, no logos, no real brand names, no emojis.

## 83. ui-vs-ux: UI vs UX: what is the difference?

**Title:** UI vs UX: what is the difference?

**Description:**
UI is how the screen looks: buttons, colours, fonts and layout. UX is how the whole experience works: whether you can finish the task, how long it takes and whether you feel stuck. The viewer learns the rule that UI is the look and UX is the path, using a checkout page as the example.

#ui #ux #design #uidesign #shorts

**Thumbnail prompt for ChatGPT:**
> Vertical 9:16 image, 1080x1920. Off-white background. "UI or UX?" in large bold black letters. One central illustration of a phone screen with a blue button on the left and a dotted path of four steps on the right, with the path in coral. Flat design, high contrast, lots of negative space. No people, no logos, no real brand names, no emojis.

# Can you explain the code AI wrote?
**Title:** Can you explain the code AI wrote?

**Description:**
AI can build a whole project, but an interviewer will ask why it is built that way. Use three questions to test whether you can defend your own code: the layers, the login check and what breaks first under load.

#ai #coding #interview #webdev #shorts

**Thumbnail prompt for ChatGPT:**
> Vertical 9:16 image, 1080x1920. Dark navy background. Text, exact, in quotes: "Can you defend it?". One central illustration: a stack of three glowing blue code blocks with a coral question mark floating above. Flat design, high contrast, lots of negative space. No people, no logos, no real brand names, no emojis.

---

# Stop installing 25 Claude Code plugins
**Title:** Stop installing 25 Claude Code plugins

**Description:**
A long plugin list slows your setup and adds noise to every session. Pick plugins by the job they do: shorter answers, a second review pass, and a project scanner, then remove what you do not use.

#claudecode #ai #devtools #productivity #shorts

**Thumbnail prompt for ChatGPT:**
> Vertical 9:16 image, 1080x1920. Dark background with a faint grid. Text, exact, in quotes: "3 plugins". One central illustration: three glowing blue tiles in a row, with a faded pile of twenty small tiles below. Flat design, high contrast, lots of negative space. No people, no logos, no real brand names, no emojis.

---

# Why your AI website looks generic
**Title:** Why your AI website looks generic

**Description:**
An AI-built site often looks like every other AI site: purple gradients, the same cards, the same fonts. The fix is a clear design direction, a real screenshot to copy from, and a check at phone width before you ship.

#webdesign #ai #frontend #design #shorts

**Thumbnail prompt for ChatGPT:**
> Vertical 9:16 image, 1080x1920. Dark background. Text, exact, in quotes: "Looks generic?". One central illustration: a purple gradient web page mock with a coral badge that reads "same", beside a blank page outline. Flat design, high contrast, lots of negative space. No people, no logos, no real brand names, no emojis.

---

# Hick's Law: too many buttons kill apps
**Title:** Hick's Law: too many buttons kill apps

**Description:**
Hick's Law says the more choices a person sees, the longer they take to decide. Give every screen one main action, make it stand out, hide advanced options, and never give two buttons equal weight.

#uxdesign #design #appdesign #ux #shorts

**Thumbnail prompt for ChatGPT:**
> Vertical 9:16 image, 1080x1920. Dark navy background. Text, exact, in quotes: "Too many choices". One central illustration: a grid of twelve small grey buttons with one bright blue button in the middle. Flat design, high contrast, lots of negative space. No people, no logos, no real brand names, no emojis.

---

# App launch legal checklist for AI apps
**Title:** App launch legal checklist for AI apps

**Description:**
Before you launch an AI-built app, check the basics: privacy and terms pages, consent for cookies and marketing, a way for users to delete their data, and trackers that wait for consent. This is general information, not legal advice; have a lawyer review the pages.

#appdev #privacy #startup #checklist #shorts

**Thumbnail prompt for ChatGPT:**
> Vertical 9:16 image, 1080x1920. Dark background. Text, exact, in quotes: "Launch checklist". One central illustration: a checklist card with three ticked rows and one empty coral row. Flat design, high contrast, lots of negative space. No people, no logos, no real brand names, no emojis.

---

# Why your AI agent stops halfway
**Title:** Why your AI agent stops halfway

**Description:**
Coding agents lose the thread when a task is too big or the chat fills up. Break the work into phases, keep the plan in a file, verify each phase with tests, and review the diff before you commit.

#ai #codingagents #programming #devtools #shorts

**Thumbnail prompt for ChatGPT:**
> Vertical 9:16 image, 1080x1920. Dark background. Text, exact, in quotes: "Stops halfway". One central illustration: a row of four blue phase blocks, the last one cut off by a coral line. Flat design, high contrast, lots of negative space. No people, no logos, no real brand names, no emojis.

---

# From app idea to app store, step by step
**Title:** From app idea to app store, step by step

**Description:**
A simple order for building an AI-assisted app: brainstorm, write a one-page spec, build small tasks, check the data, keep the code in Git, test on a real phone, then make a release build and submit it.

#appdevelopment #ai #expo #startup #shorts

**Thumbnail prompt for ChatGPT:**
> Vertical 9:16 image, 1080x1920. Dark background. Text, exact, in quotes: "Idea to store". One central illustration: three connected rounded stage boxes labelled Build, Submit, Store, with the first one highlighted in blue. Flat design, high contrast, lots of negative space. No people, no logos, no real brand names, no emojis.

---

# Mobile tab bar: 5 rules people expect
**Title:** Mobile tab bar: 5 rules people expect

**Description:**
Users already know how a good mobile app is laid out. Keep the bottom tab bar to five items, put home on the left and profile on the right, keep the main action in thumb reach, and test the navigation with a real person.

#mobiledesign #uxdesign #appdesign #design #shorts

**Thumbnail prompt for ChatGPT:**
> Vertical 9:16 image, 1080x1920. Dark blue background with a faint grid. Text, exact, in quotes: "5 tabs max". One central illustration: a phone outline with a five-icon tab bar at the bottom, the first icon highlighted in blue. Flat design, high contrast, lots of negative space. No people, no logos, no real brand names, no emojis.

---

# Four Claude Code skills to try
**Title:** Four Claude Code skills to try

**Description:**
Four kinds of Claude Code skill can change how you work: an answer-first skill, a research hand-off, a launch clip maker and a video reader. Each one costs tokens and time, so test it on a small project first.

#claudecode #ai #devtools #coding #shorts

**Thumbnail prompt for ChatGPT:**
> Vertical 9:16 image, 1080x1920. Dark background. Text, exact, in quotes: "4 skills". One central illustration: four glowing blue cards in a 2 by 2 grid, one with a coral border. Flat design, high contrast, lots of negative space. No people, no logos, no real brand names, no emojis.

---

# Five AI repos to learn from in 2027
**Title:** Five AI repos to learn from in 2027

**Description:**
A learning order for AI in 2027: a beginner course, a small language model you write yourself, agents for beginners, machine learning with real engineering practice, and a collection of AI apps to break and rebuild.

#ai #machinelearning #learntocode #programming #shorts

**Thumbnail prompt for ChatGPT:**
> Vertical 9:16 image, 1080x1920. Dark background. Text, exact, in quotes: "5 AI repos". One central illustration: five stacked blue rounded bars, each one slightly longer than the last, with a coral arrow pointing up. Flat design, high contrast, lots of negative space. No people, no logos, no real brand names, no emojis.


## 94. repomix-pack-repo-for-ai: Pack your repo into one file for Claude

**Title:** Pack your repo into one file for Claude

**Description:**
Pasting code into an AI chat file by file burns tokens and still misses files. Repomix packs your whole project into one file, counts tokens per file, and leaves out secrets. Repo: https://github.com/yamadashy/repomix

#repomix #claude #ai #coding #tokens #shorts

**Thumbnail prompt for ChatGPT:**
> Vertical 9:16 image, 1080x1920. Near-black background. "One file" in large bold white letters. One central illustration of several small file cards merging into one larger card, the larger card in coral. Flat design, high contrast, lots of negative space. No people, no logos, no real brand names, no emojis.

## 95. k6-load-test-api: Load test your API before launch day

**Title:** Load test your API before launch day

**Description:**
Your API can work for one user and still break at a thousand. k6 is a free load testing tool: you write a short JavaScript file, run it, and set a limit that fails the run when it is missed. Repo: https://github.com/grafana/k6

#k6 #loadtesting #testing #devops #api #shorts

**Thumbnail prompt for ChatGPT:**
> Vertical 9:16 image, 1080x1920. Near-black background. "1000 users" in large bold white letters. One central illustration of a line graph rising steeply, with the peak point marked in coral. Flat design, high contrast, lots of negative space. No people, no logos, no real brand names, no emojis.

## 96. dive-docker-image-size: Why your Docker image is so big

**Title:** Why your Docker image is so big

**Description:**
A Docker image is built in layers, and every layer you add stays in the image. Dive is a free tool that lets you open each layer and see which files are wasting space, and it can give a pass or fail result in your CI pipeline. Repo: https://github.com/wagoodman/dive

#docker #devops #containers #dive #shorts

**Thumbnail prompt for ChatGPT:**
> Vertical 9:16 image, 1080x1920. Near-black background. "1 GB?" in large bold white letters. One central illustration of a stack of flat layer cards, the bottom-most bloated layer in coral. Flat design, high contrast, lots of negative space. No people, no logos, no real brand names, no emojis.

## 97. duckdb-sql-on-csv: Run SQL on a CSV file, no server needed

**Title:** Run SQL on a CSV file, no server needed

**Description:**
Excel freezes on a two-million-row file, but you can query the same file with SQL. DuckDB is a free analytics database that reads CSV, Parquet and JSON directly, so there is no import step and no server to run. Repo: https://github.com/duckdb/duckdb

#duckdb #sql #dataanalysis #data #python #shorts

**Thumbnail prompt for ChatGPT:**
> Vertical 9:16 image, 1080x1920. Near-black background. "SQL on CSV" in large bold white letters. One central illustration of a spreadsheet grid feeding into a small query card, the query card highlighted in coral. Flat design, high contrast, lots of negative space. No people, no logos, no real brand names, no emojis.

## 98. mermaid-plan-as-text: Draw your plan as text, GitHub shows it

**Title:** Draw your plan as text, GitHub shows it

**Description:**
Slides go out of date, but a diagram written as text can be reviewed and changed with your code. Mermaid turns a few lines of text into flowcharts, sequence diagrams and Gantt charts, and GitHub draws them inside markdown files. Repo: https://github.com/mermaid-js/mermaid

#mermaid #planning #documentation #github #diagrams #shorts

**Thumbnail prompt for ChatGPT:**
> Vertical 9:16 image, 1080x1920. Off-white background. "Plan as text" in large bold black letters. One central illustration of three small boxes joined by arrows, the last box in coral. Flat design, high contrast, lots of negative space. No people, no logos, no real brand names, no emojis.

## 99. ccusage-claude-token-cost: See what your Claude Code tokens cost

**Title:** See what your Claude Code tokens cost

**Description:**
Claude Code usage can feel random, and one long session can use up your limit. ccusage is a free command line tool that reads the usage logs already on your computer and shows tokens and estimated cost per day, week or session. Repo: https://github.com/ccusage/ccusage

#claudecode #claude #tokens #ai #productivity #shorts

**Thumbnail prompt for ChatGPT:**
> Vertical 9:16 image, 1080x1920. Near-black background. "Where did the tokens go?" in large bold white letters. One central illustration of a daily bar chart with one tall bar in coral. Flat design, high contrast, lots of negative space. No people, no logos, no real brand names, no emojis.

## DSA 01. dsa-01-two-pointers: Two pointers: find a pair in a sorted array

**Title:** Two pointers: find a pair in a sorted array

**Description:**
Sorted data and a pair to find? Put one pointer at each end and move the one that fixes the sum. This walks LeetCode 167 step by step, with the Java and Python loops. Problem: https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/

#dsa #leetcode #java #python #algorithms #shorts

**Thumbnail prompt for ChatGPT:**
> Vertical 9:16 image, 1080x1920. Near-black background. "Two pointers" in large bold white letters. One central illustration of a row of five number boxes with an arrow from each end pointing inward, the left arrow in blue. Flat design, high contrast, lots of negative space. No people, no logos, no real brand names, no emojis.

## DSA 02. dsa-02-sliding-window: Sliding window: longest substring, no repeats

**Title:** Sliding window: longest substring, no repeats

**Description:**
Longest or shortest part of a row? Keep one window and move its edges instead of checking every piece again. This walks LeetCode 3 with Java and Python. Problem: https://leetcode.com/problems/longest-substring-without-repeating-characters/

#dsa #leetcode #java #python #slidingwindow #shorts

**Thumbnail prompt for ChatGPT:**
> Vertical 9:16 image, 1080x1920. Near-black background. "Sliding window" in large bold white letters. One central illustration of a row of letter boxes with a blue outline box around three of them, one repeated letter in coral. Flat design, high contrast, lots of negative space. No people, no logos, no real brand names, no emojis.

## DSA 03. dsa-03-prefix-sum: Prefix sum: answer range sums in one step

**Title:** Prefix sum: answer range sums in one step

**Description:**
Many sum questions on the same list? Build running totals once, then every range is one subtraction. This walks LeetCode 303 with Java and Python. Problem: https://leetcode.com/problems/range-sum-query-immutable/

#dsa #leetcode #java #python #prefixsum #shorts

**Thumbnail prompt for ChatGPT:**
> Vertical 9:16 image, 1080x1920. Near-black background. "Prefix sum" in large bold white letters. One central illustration of a row of running-total boxes with two boxes highlighted in blue and a minus sign between them. Flat design, high contrast, lots of negative space. No people, no logos, no real brand names, no emojis.

## DSA 04. dsa-04-hash-map: Hash map: find a pair in one pass

**Title:** Hash map: find a pair in one pass

**Description:**
Need a partner for each number? Store what you have seen in a map and look the partner up in one step. This walks LeetCode 1 with Java and Python. Problem: https://leetcode.com/problems/two-sum/

#dsa #leetcode #java #python #hashmap #shorts

**Thumbnail prompt for ChatGPT:**
> Vertical 9:16 image, 1080x1920. Near-black background. "Store what you saw" in large bold white letters. One central illustration of a small key-value table with two rows, the newest row in coral. Flat design, high contrast, lots of negative space. No people, no logos, no real brand names, no emojis.

## DSA 05. dsa-05-stack: Stack: check brackets in order

**Title:** Stack: check brackets in order

**Description:**
The newest open bracket must close first, and that is exactly what a stack does. This walks LeetCode 20 with Java and Python, and shows why counting brackets is not enough. Problem: https://leetcode.com/problems/valid-parentheses/

#dsa #leetcode #java #python #stack #shorts

**Thumbnail prompt for ChatGPT:**
> Vertical 9:16 image, 1080x1920. Near-black background. "Last in, first out" in large bold white letters. One central illustration of a vertical stack of three flat blocks, the top block in coral. Flat design, high contrast, lots of negative space. No people, no logos, no real brand names, no emojis.

## DSA 06. dsa-06-binary-search: Binary search: find it in 20 steps

**Title:** Binary search: find it in 20 steps

**Description:**
Sorted list and one exact value? Look at the middle and throw half away each step. This walks LeetCode 704 with Java and Python, including the safe way to compute the middle. Problem: https://leetcode.com/problems/binary-search/

#dsa #leetcode #java #python #binarysearch #shorts

**Thumbnail prompt for ChatGPT:**
> Vertical 9:16 image, 1080x1920. Near-black background. "Half each step" in large bold white letters. One central illustration of a sorted row of number boxes with the middle box in blue and the left half faded. Flat design, high contrast, lots of negative space. No people, no logos, no real brand names, no emojis.

## DSA 07. dsa-07-fast-slow-pointers: Fast and slow pointers: detect a loop

**Title:** Fast and slow pointers: detect a loop

**Description:**
Is a linked list stuck in a loop? One pointer moves one step, the other moves two. If they meet, there is a loop, and you used no extra memory. This walks LeetCode 141 with Java and Python. Problem: https://leetcode.com/problems/linked-list-cycle/

#dsa #leetcode #java #python #linkedlist #shorts

**Thumbnail prompt for ChatGPT:**
> Vertical 9:16 image, 1080x1920. Near-black background. "Fast and slow" in large bold white letters. One central illustration of a row of linked boxes with an arrow looping back, and two markers in blue and coral on different boxes. Flat design, high contrast, lots of negative space. No people, no logos, no real brand names, no emojis.

## DSA 08. dsa-08-bfs: BFS: return a tree level by level

**Title:** BFS: return a tree level by level

**Description:**
Need answers grouped by level, or the shortest number of steps? Use a queue and process one round per level. This walks LeetCode 102 with Java and Python. Problem: https://leetcode.com/problems/binary-tree-level-order-traversal/

#dsa #leetcode #java #python #bfs #shorts

**Thumbnail prompt for ChatGPT:**
> Vertical 9:16 image, 1080x1920. Near-black background. "Level by level" in large bold white letters. One central illustration of a small binary tree with three rows of circles, the middle row highlighted in blue. Flat design, high contrast, lots of negative space. No people, no logos, no real brand names, no emojis.

## DSA 09. dsa-09-backtracking: Backtracking: generate all subsets

**Title:** Backtracking: generate all subsets

**Description:**
All combinations? Choose a number, recurse, then undo the choice and try the next one. This walks LeetCode 78 with Java and Python, and shows why each subset appears exactly once. Problem: https://leetcode.com/problems/subsets/

#dsa #leetcode #java #python #backtracking #shorts

**Thumbnail prompt for ChatGPT:**
> Vertical 9:16 image, 1080x1920. Near-black background. "Choose. Undo. Repeat" in large bold white letters. One central illustration of a branching tree of small square nodes, one branch highlighted in blue and one undone branch in coral. Flat design, high contrast, lots of negative space. No people, no logos, no real brand names, no emojis.

## DSA 10. dsa-10-merge-intervals: Merge intervals: sort, then merge

**Title:** Merge intervals: sort, then merge

**Description:**
Ranges that might overlap? Sort them by start, then merge each one into the last range in a single walk. This walks LeetCode 56 with Java and Python. Problem: https://leetcode.com/problems/merge-intervals/

#dsa #leetcode #java #python #intervals #shorts

**Thumbnail prompt for ChatGPT:**
> Vertical 9:16 image, 1080x1920. Near-black background. "Sort, then merge" in large bold white letters. One central illustration of three horizontal bars where two overlapping bars join into one longer bar in blue. Flat design, high contrast, lots of negative space. No people, no logos, no real brand names, no emojis.

## DSA 11. dsa-11-heap-kth-largest: Heap: find the kth largest with a size-k heap

**Title:** Heap: find the kth largest with a size-k heap

**Description:**
Need the top k of a huge list? Do not sort it all. Keep a small heap of k numbers and pop the smallest, which walks LeetCode 215 step by step in Java and Python. Problem: https://leetcode.com/problems/kth-largest-element-in-an-array/

#dsa #leetcode #java #python #heap #shorts

**Thumbnail prompt for ChatGPT:**
> Vertical 9:16 image, 1080x1920. Near-black background. "Top k" in large bold white letters. One central illustration of a small stack of three boxes with the smallest box on top, a blue ring around them, and a coral box falling out of the top. Flat design, high contrast, lots of negative space. No people, no logos, no real brand names, no emojis.

## DSA 12. dsa-12-monotonic-stack: Monotonic stack: days until a warmer day

**Title:** Monotonic stack: days until a warmer day

**Description:**
For each day, how many days until a warmer one? A stack of waiting days answers every question in one pass. This walks LeetCode 739 with the Java and Python loops. Problem: https://leetcode.com/problems/daily-temperatures/

#dsa #leetcode #java #python #stack #shorts

**Thumbnail prompt for ChatGPT:**
> Vertical 9:16 image, 1080x1920. Near-black background. "Wait for warmer" in large bold white letters. One central illustration of a thermometer row with a tall blue stack of day tiles and one coral tile being popped off. Flat design, high contrast, lots of negative space. No people, no logos, no real brand names, no emojis.

## DSA 13. dsa-13-tree-depth: Tree recursion: max depth of a binary tree

**Title:** Tree recursion: max depth of a binary tree

**Description:**
How deep is a tree? Answer the two smaller trees first, then add one. This walks LeetCode 104 step by step, with the base case that beginners forget, in Java and Python. Problem: https://leetcode.com/problems/maximum-depth-of-binary-tree/

#dsa #leetcode #java #python #tree #shorts

**Thumbnail prompt for ChatGPT:**
> Vertical 9:16 image, 1080x1920. Near-black background. "How deep?" in large bold white letters. One central illustration of a small binary tree with depth numbers 1, 2 and 3 on its nodes, the root highlighted in blue. Flat design, high contrast, lots of negative space. No people, no logos, no real brand names, no emojis.

## DSA 14. dsa-14-grid-islands: Grid flood fill: count the islands

**Title:** Grid flood fill: count the islands

**Description:**
A map of land and water: how many separate islands? Scan the grid, and when you find land, flood fill the whole piece so it is never counted twice. This walks LeetCode 200 in Java and Python. Problem: https://leetcode.com/problems/number-of-islands/

#dsa #leetcode #java #python #grid #shorts

**Thumbnail prompt for ChatGPT:**
> Vertical 9:16 image, 1080x1920. Near-black background. "Count the islands" in large bold white letters. One central illustration of a 5 by 4 grid with three blue islands made of connected squares and dark water squares between them. Flat design, high contrast, lots of negative space. No people, no logos, no real brand names, no emojis.

## DSA 15. dsa-15-dp-climbing-stairs: Dynamic programming: climbing stairs

**Title:** Dynamic programming: climbing stairs

**Description:**
Count the ways to the top when you climb one or two steps at a time. Each answer is the sum of the two before it, so you only keep two numbers. This walks LeetCode 70 in Java and Python. Problem: https://leetcode.com/problems/climbing-stairs/

#dsa #leetcode #java #python #dynamicprogramming #shorts

**Thumbnail prompt for ChatGPT:**
> Vertical 9:16 image, 1080x1920. Near-black background. "Count the ways" in large bold white letters. One central illustration of a staircase of blocks, each step taller than the last, with numbers 1, 2, 3, 5, 8 on the steps and the top block in blue. Flat design, high contrast, lots of negative space. No people, no logos, no real brand names, no emojis.

## DSA 16. dsa-16-dp-coin-change: DP coin change: the fewest coins

**Title:** DP coin change: the fewest coins

**Description:**
What is the fewest coins for 11 cents with coins of 1, 2 and 5? Build a table from zero up, where each amount uses the amounts before it. The greedy shortcut fails on some coin sets, and the table does not. This walks LeetCode 322 in Java and Python. Problem: https://leetcode.com/problems/coin-change/

#dsa #leetcode #java #python #dynamicprogramming #shorts

**Thumbnail prompt for ChatGPT:**
> Vertical 9:16 image, 1080x1920. Near-black background. "Fewest coins" in large bold white letters. One central illustration of three round coins in blue and a row of table cells with numbers 0 to 11 filling up, the last cell highlighted. Flat design, high contrast, lots of negative space. No people, no logos, no real brand names, no emojis.

## DSA 17. dsa-17-reverse-linked-list: Linked list: reverse it in one pass

**Title:** Linked list: reverse it in one pass

**Description:**
How do you flip a linked list without extra memory? Save the next box, point the current box backward, then move two names forward. This walks LeetCode 206 step by step in Java and Python. Problem: https://leetcode.com/problems/reverse-linked-list/

#dsa #leetcode #java #python #linkedlist #shorts

**Thumbnail prompt for ChatGPT:**
> Vertical 9:16 image, 1080x1920. Near-black background. "Flip the chain" in large bold white letters. One central illustration of three linked boxes in a row with the arrows reversed, the first box in blue and the arrow between two boxes highlighted in coral. Flat design, high contrast, lots of negative space. No people, no logos, no real brand names, no emojis.

## DSA 18. dsa-18-greedy-jump-game: Greedy: can you reach the last index?

**Title:** Greedy: can you reach the last index?

**Description:**
Each number is the most steps you may jump. Track the farthest cell you can reach while you walk forward, and stop only if you get stuck. This walks LeetCode 55 in Java and Python. Problem: https://leetcode.com/problems/jump-game/

#dsa #leetcode #java #python #greedy #shorts

**Thumbnail prompt for ChatGPT:**
> Vertical 9:16 image, 1080x1920. Near-black background. "Can you reach?" in large bold white letters. One central illustration of a row of five cells with a blue reach bar spanning the first four and a coral marker stuck on the fifth. Flat design, high contrast, lots of negative space. No people, no logos, no real brand names, no emojis.

## DSA 19. dsa-19-bit-xor-single-number: Bit manipulation: find the single number

**Title:** Bit manipulation: find the single number

**Description:**
Every number appears twice except one. XOR cancels each pair to zero and leaves the single number, in one pass with one variable. This walks LeetCode 136 in Java and Python. Problem: https://leetcode.com/problems/single-number/

#dsa #leetcode #java #python #bitmanipulation #shorts

**Thumbnail prompt for ChatGPT:**
> Vertical 9:16 image, 1080x1920. Near-black background. "Pairs cancel" in large bold white letters. One central illustration of five number tiles where four form two matched pairs in blue, and one single tile in coral left standing. Flat design, high contrast, lots of negative space. No people, no logos, no real brand names, no emojis.

## DSA 20. dsa-20-binary-search-answer: Binary search on the answer: Koko's bananas

**Title:** Binary search on the answer: Koko's bananas

**Description:**
What is the slowest eating speed that still finishes in time? If a speed works, every faster speed works too, so binary search finds the smallest one. This walks LeetCode 875 in Java and Python. Problem: https://leetcode.com/problems/koko-eating-bananas/

#dsa #leetcode #java #python #binarysearch #shorts

**Thumbnail prompt for ChatGPT:**
> Vertical 9:16 image, 1080x1920. Near-black background. "Binary search the answer" in large bold white letters. One central illustration of four vertical bars of different heights with a horizontal blue speed line cutting across them and a coral marker showing the lowest working line. Flat design, high contrast, lots of negative space. No people, no logos, no real brand names, no emojis.


## DSA 21. dsa-21-sliding-window-max: Sliding window maximum with a deque

**Title:** Sliding window max: keep a deque that can win

**Description:**
What is the biggest number in each window as it slides across a list? Rescanning every window is slow, so this keeps a deque of the numbers that could still be the maximum. This walks LeetCode 239 in Java and Python. Problem: https://leetcode.com/problems/sliding-window-maximum/

#dsa #leetcode #java #python #deque #slidingwindow #shorts

**Thumbnail prompt for ChatGPT:**
> Vertical 9:16 image, 1080x1920. Near-black background. "Window max" in large bold white letters. One central illustration of a row of number tiles with a blue window frame over three of them and a short coral-outlined deque of boxes below, the front box highlighted. Flat design, high contrast, lots of negative space. No people, no logos, no real brand names, no emojis.

## DSA 22. dsa-22-trapping-rain-water: Trapping rain water with two pointers

**Title:** Trapping rain water: two pointers, lower side moves

**Description:**
How much rain stays in the dips between bars? A scan from each bar is too slow, so this uses two pointers from both ends and always moves the lower side, which makes the water at that side known. This walks LeetCode 42 in Java and Python. Problem: https://leetcode.com/problems/trapping-rain-water/

#dsa #leetcode #java #python #twopointers #algorithms #shorts

**Thumbnail prompt for ChatGPT:**
> Vertical 9:16 image, 1080x1920. Near-black background. "Move the lower side" in large bold white letters. One central illustration of six bars of different heights with blue water filling the dips between them and two coral pointer markers at both ends. Flat design, high contrast, lots of negative space. No people, no logos, no real brand names, no emojis.

## DSA 23. dsa-23-longest-common-subsequence: Longest common subsequence with a 2D table

**Title:** Longest common subsequence: fill a grid

**Description:**
How much of two texts is still shared, in the same order? Trying every subset is too slow, so this fills a grid of prefix answers: a match adds one on the diagonal, a mismatch takes the bigger neighbour. This walks LeetCode 1143 in Java and Python. Problem: https://leetcode.com/problems/longest-common-subsequence/

#dsa #leetcode #java #python #dynamicprogramming #algorithms #shorts

**Thumbnail prompt for ChatGPT:**
> Vertical 9:16 image, 1080x1920. Near-black background. "Fill the grid" in large bold white letters. One central illustration of a small numbers grid with blue cells building up diagonally from a corner, one coral cell at the bottom right showing the final value. Flat design, high contrast, lots of negative space. No people, no logos, no real brand names, no emojis.

## DSA 24. dsa-24-number-of-provinces: Count groups with union find

**Title:** Count groups with union find

**Description:**
How many separate groups are there when the links arrive one at a time? Each city starts alone, and each new link merges two groups if their roots differ, so the count drops by one. This walks LeetCode 547 in Java and Python. Problem: https://leetcode.com/problems/number-of-provinces/

#dsa #leetcode #java #python #unionfind #algorithms #shorts

**Thumbnail prompt for ChatGPT:**
> Vertical 9:16 image, 1080x1920. Near-black background. "Count the groups" in large bold white letters. One central illustration of a three-by-three grid of 1s and 0s with two blue linked city circles and one lone grey circle beside them. Flat design, high contrast, lots of negative space. No people, no logos, no real brand names, no emojis.

## DSA 25. dsa-25-course-schedule: Course schedule with topological sort

**Title:** Course schedule: finish the zero-count courses

**Description:**
Can you finish every course when some need others first? Count what each course still waits on, start with the courses that wait on nothing, and unlock the next ones as you go. If some courses never reach zero, there is a cycle. This walks LeetCode 207 in Java and Python. Problem: https://leetcode.com/problems/course-schedule/

#dsa #leetcode #java #python #topologicalsort #graphs #shorts

**Thumbnail prompt for ChatGPT:**
> Vertical 9:16 image, 1080x1920. Near-black background. "Zero waiting first" in large bold white letters. One central illustration of four course boxes with waiting counts, the zero-count box in blue, and a queue strip of two blue boxes below. Flat design, high contrast, lots of negative space. No people, no logos, no real brand names, no emojis.

## DSA 26. dsa-26-network-delay-time: Network delay with Dijkstra and a min heap

**Title:** Network delay: Dijkstra with a min heap

**Description:**
How long until the signal reaches every server, when each wire takes a different time? Always expand the closest unfinished node next, and skip heap entries that are out of date. This walks LeetCode 743 in Java and Python. Problem: https://leetcode.com/problems/network-delay-time/

#dsa #leetcode #java #python #dijkstra #graphs #shorts

**Thumbnail prompt for ChatGPT:**
> Vertical 9:16 image, 1080x1920. Near-black background. "Closest node first" in large bold white letters. One central illustration of four circles joined by thin wires, with blue distance labels 0, 1, 1 and 2 and a coral marker on the farthest node. Flat design, high contrast, lots of negative space. No people, no logos, no real brand names, no emojis.

## DSA 27. dsa-27-trie-prefix-search: Trie for prefix search

**Title:** Trie: prefix search in a tree of letters

**Description:**
How does a search box find every word that starts with the letters you typed? A trie shares the path for words with the same start, so lookups take time equal to the word length. This walks LeetCode 208 in Java and Python. Problem: https://leetcode.com/problems/implement-trie-prefix-tree/

#dsa #leetcode #java #python #trie #datastructures #shorts

**Thumbnail prompt for ChatGPT:**
> Vertical 9:16 image, 1080x1920. Near-black background. "Share the start" in large bold white letters. One central illustration of a vertical chain of six circles labelled with letters, the end of one word marked with a thick blue ring and a coral flag. Flat design, high contrast, lots of negative space. No people, no logos, no real brand names, no emojis.

## DSA 28. dsa-28-kadane-max-subarray: Kadane's algorithm for the best run

**Title:** Kadane's algorithm: best run of numbers

**Description:**
Which run of neighbouring numbers has the largest sum? Trying every start and end is order n squared, but keeping the best run that ends at each number finds it in one pass. This walks LeetCode 53 in Java and Python. Problem: https://leetcode.com/problems/maximum-subarray/

#dsa #leetcode #java #python #kadane #algorithms #shorts

**Thumbnail prompt for ChatGPT:**
> Vertical 9:16 image, 1080x1920. Near-black background. "Extend or restart" in large bold white letters. One central illustration of a row of number tiles, the best run boxed in blue, one coral tile below zero. Flat design, high contrast, lots of negative space. No people, no logos, no real brand names, no emojis.

## DSA 29. dsa-29-lowest-common-ancestor: Lowest common ancestor in a binary tree

**Title:** Lowest common ancestor in a binary tree

**Description:**
What is the closest node that has both p and q below it? Ask each side of the tree whether it found p or q: if both sides hit, the current node is the answer. This walks LeetCode 236 in Java and Python. Problem: https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-tree/

#dsa #leetcode #java #python #binarytree #recursion #shorts

**Thumbnail prompt for ChatGPT:**
> Vertical 9:16 image, 1080x1920. Near-black background. "Both sides hit" in large bold white letters. One central illustration of a small binary tree with two blue marked nodes on different branches and a coral ring on the node where they meet. Flat design, high contrast, lots of negative space. No people, no logos, no real brand names, no emojis.

## DSA 30. dsa-30-lru-cache: LRU cache: evict the least recently used

**Title:** LRU cache: evict the least recently used

**Description:**
A cache has room for two items, so which one goes when a new one arrives? A hash map gives instant lookup and an ordered list tracks use, so a read or a write moves a key to the newest end and the oldest is evicted. This walks LeetCode 146 in Java and Python. Problem: https://leetcode.com/problems/lru-cache/

#dsa #leetcode #java #python #lrucache #designpatterns #shorts

**Thumbnail prompt for ChatGPT:**
> Vertical 9:16 image, 1080x1920. Near-black background. "Drop the oldest" in large bold white letters. One central illustration of two slots in a row, the left one in coral marked least recent, the right one blue marked most recent, and a small hash map grid above them. Flat design, high contrast, lots of negative space. No people, no logos, no real brand names, no emojis.

## ARCH 01. arch-request-journey: What happens when you press enter

**Title:** What happens in the one second after you press enter

**Description:**
You type a website address and the page appears in about a second. This walks the five steps in between: the client, DNS, the server, the database and the response. The rule to remember is that the client asks, the server decides and the database stores.

#systemdesign #architecture #backend #webdev #shorts

**Thumbnail prompt for ChatGPT:**
> Vertical 9:16 image, 1080x1920. Near-black background. "One second" in large bold white letters. One central illustration of a row of five connected boxes with a small blue dot travelling along them. Flat design, high contrast, lots of negative space. No people, no logos, no real brand names, no emojis.

## ARCH 02. arch-monolith-vs-microservices: Monolith or microservices

**Title:** Monolith or microservices? Start with one app

**Description:**
One app with fifty developers breaks something on every change, so people want to split it. Microservices bring independent deploys but add network calls, more deployments and more to debug. Start with a monolith with clear modules, and split only when a real problem forces it.

#systemdesign #architecture #microservices #backend #shorts

**Thumbnail prompt for ChatGPT:**
> Vertical 9:16 image, 1080x1920. Near-black background. "Start with one app" in large bold white letters. One central illustration of one large box with four small blocks inside on the left, and the same four blocks separated on the right. Flat design, high contrast, lots of negative space. No people, no logos, no real brand names, no emojis.

## ARCH 03. arch-load-balancer: What a load balancer does

**Title:** What a load balancer does for your app

**Description:**
One server is one point of failure, and every user waits when it gets busy. A load balancer sits in front of your servers, spreads requests across them and removes any server that stops answering health checks. It only works well when any server can answer any request.

#systemdesign #architecture #loadbalancer #backend #shorts

**Thumbnail prompt for ChatGPT:**
> Vertical 9:16 image, 1080x1920. Near-black background. "Spread the load" in large bold white letters. One central illustration of one box fanning out to three smaller boxes with thin blue lines, one of the lines ending in a coral cross. Flat design, high contrast, lots of negative space. No people, no logos, no real brand names, no emojis.

## ARCH 04. arch-cdn: Why a CDN makes your site faster

**Title:** Why a CDN makes your site load faster

**Description:**
Your server is in one city, so users on the other side of the world wait for every image. A CDN keeps copies of static files on servers close to each user, so most requests never reach your server. Private data should stay on your server, because a shared copy must never hold one person's data.

#systemdesign #architecture #cdn #webperformance #shorts

**Thumbnail prompt for ChatGPT:**
> Vertical 9:16 image, 1080x1920. Near-black background. "Closer to users" in large bold white letters. One central illustration of a single distant box with a dashed line to several nearby small boxes arranged around a globe outline. Flat design, high contrast, lots of negative space. No people, no logos, no real brand names, no emojis.

## ARCH 05. arch-scale-up-vs-out: Scale up or scale out

**Title:** Scale up or scale out? The real difference

**Description:**
When your app is slow, you can buy a bigger server or run more servers. Scaling up is the quickest fix, but one machine has a limit and is still one point of failure. Scaling out works only when servers keep no user data between requests.

#systemdesign #architecture #scaling #backend #shorts

**Thumbnail prompt for ChatGPT:**
> Vertical 9:16 image, 1080x1920. Near-black background. "Up or out?" in large bold white letters. One central illustration of one tall box on the left and a group of smaller boxes on the right, joined by a blue arrow. Flat design, high contrast, lots of negative space. No people, no logos, no real brand names, no emojis.

## ARCH 06. arch-database-replication: Database replicas

**Title:** Database replicas: one writer, many readers

**Description:**
One database does every read and every write, so it gets tired when many people read at once. A replica copies the primary and serves reads, but it lags a little behind, so read your own writes from the primary. Replicas help reads, not writes.

#systemdesign #architecture #database #replication #shorts

**Thumbnail prompt for ChatGPT:**
> Vertical 9:16 image, 1080x1920. Near-black background. "One writer, many readers" in large bold white letters. One central illustration of one large cylinder labelled with a blue dot, copying to two smaller cylinders below it. Flat design, high contrast, lots of negative space. No people, no logos, no real brand names, no emojis.

## ARCH 07. arch-sharding: Sharding by user

**Title:** Sharding: split one database by user

**Description:**
When writes outgrow one database, sharding splits the data across several databases by a key like the user id. A router reads the key and sends each request to the right shard. Shard only when one good database truly cannot keep up, because joins and transactions across shards get hard.

#systemdesign #architecture #sharding #database #shorts

**Thumbnail prompt for ChatGPT:**
> Vertical 9:16 image, 1080x1920. Near-black background. "Split by user" in large bold white letters. One central illustration of a router box above two smaller boxes labelled with a blue range on the left and a coral range on the right. Flat design, high contrast, lots of negative space. No people, no logos, no real brand names, no emojis.

## ARCH 08. arch-message-queue: Message queues

**Title:** Message queues: why your checkout should not wait

**Description:**
Sending emails, invoices and stock updates inside one request makes the user wait, and one slow step fails the whole order. A message queue lets the web server record the work, reply at once and let workers finish later. Workers must handle a repeated message safely, because a message can arrive twice.

#systemdesign #architecture #messagequeue #backend #shorts

**Thumbnail prompt for ChatGPT:**
> Vertical 9:16 image, 1080x1920. Near-black background. "Reply first, work later" in large bold white letters. One central illustration of a horizontal line of small blocks flowing from one box into three worker boxes. Flat design, high contrast, lots of negative space. No people, no logos, no real brand names, no emojis.

## ARCH 09. arch-api-gateway: API gateway

**Title:** API gateway: one front door for your services

**Description:**
Five services mean five addresses, five login checks and five error styles for your app to handle. An API gateway gives the app one front door that checks identity, limits traffic and logs requests, then routes to the right service. Keep business rules inside the services, not in the gateway.

#systemdesign #architecture #apigateway #backend #shorts

**Thumbnail prompt for ChatGPT:**
> Vertical 9:16 image, 1080x1920. Near-black background. "One front door" in large bold white letters. One central illustration of one box routing to five smaller boxes in a row through a single blue door shape. Flat design, high contrast, lots of negative space. No people, no logos, no real brand names, no emojis.

## ARCH 10. arch-cap-theorem: CAP theorem

**Title:** CAP theorem in one minute: pick your trade-off

**Description:**
When the network splits, a distributed system cannot both show the same data everywhere and answer every request. A bank chooses correct data and refuses to answer until it can confirm, while a social feed keeps answering with older data. Pick the trade-off for each feature, not once for the whole app.

#systemdesign #architecture #captheorem #distributedsystems #shorts

**Thumbnail prompt for ChatGPT:**
> Vertical 9:16 image, 1080x1920. Near-black background. "Correct or answering?" in large bold white letters. One central illustration of two boxes with a broken blue line between them and a coral crack in the middle. Flat design, high contrast, lots of negative space. No people, no logos, no real brand names, no emojis.

## ARCH 11. arch-consistent-hashing: Consistent hashing

**Title:** Consistent hashing: add a server, move few keys

**Description:**
With key mod the server count, adding one server changes where almost every key lives. Consistent hashing puts servers and keys on a ring, so a key belongs to the next server clockwise, and only keys near a change move. Several spots per server keep the load even.

#systemdesign #architecture #consistenthashing #cache #shorts

**Thumbnail prompt for ChatGPT:**
> Vertical 9:16 image, 1080x1920. Near-black background. "Move only a few keys" in large bold white letters. One central illustration of a ring with four small server squares and a new blue server square, with a few coral key dots near it. Flat design, high contrast, lots of negative space. No people, no logos, no real brand names, no emojis.

## ARCH 12. arch-circuit-breaker: Circuit breaker

**Title:** Circuit breaker: stop calling a broken service

**Description:**
If the payment service is down and every call waits thirty seconds, your checkout threads fill up and your whole site fails. A circuit breaker watches the failures, opens when too many fail, and fails fast with a clear message until a test call succeeds. Set a timeout on every outside call and have a fallback ready.

#systemdesign #architecture #circuitbreaker #resilience #shorts

**Thumbnail prompt for ChatGPT:**
> Vertical 9:16 image, 1080x1920. Near-black background. "Fail fast" in large bold white letters. One central illustration of a blue switch between two boxes, with the switch shown open in coral. Flat design, high contrast, lots of negative space. No people, no logos, no real brand names, no emojis.

## ARCH 13. arch-idempotency-keys: Idempotency keys

**Title:** Idempotency keys: stop double charges

**Description:**
A double tap or a retry after a timeout can send the same payment twice and charge the customer twice. An idempotency key is made once per action and sent with every retry, and the server saves the result under that key. The same key returns the saved answer instead of charging again.

#systemdesign #architecture #idempotency #payments #shorts

**Thumbnail prompt for ChatGPT:**
> Vertical 9:16 image, 1080x1920. Near-black background. "Charged once" in large bold white letters. One central illustration of a small key shape opening a box with one coin inside, and three coral duplicate coins held back outside. Flat design, high contrast, lots of negative space. No people, no logos, no real brand names, no emojis.

## ARCH 14. arch-cqrs: CQRS

**Title:** CQRS: split reads from writes

**Description:**
One database that serves heavy list queries and also takes writes makes them fight over the same rows. CQRS splits commands that change data from queries that read it, with a read copy shaped for fast reads that stays in sync through events. Use it when reads and writes truly differ, not for a simple app.

#systemdesign #architecture #cqrs #database #shorts

**Thumbnail prompt for ChatGPT:**
> Vertical 9:16 image, 1080x1920. Near-black background. "Split reads and writes" in large bold white letters. One central illustration of one box splitting into two boxes, one labelled with a blue arrow pointing in and one with a blue arrow pointing out. Flat design, high contrast, lots of negative space. No people, no logos, no real brand names, no emojis.

## ARCH 15. arch-event-sourcing: Event sourcing

**Title:** Event sourcing: keep every change, not the latest

**Description:**
A table that holds only the latest status cannot tell you who changed it, when, or from what. Event sourcing stores every change as an event and rebuilds the current state by replaying them, with snapshots to keep replays fast. It suits payments and orders, but a profile page does not need it.

#systemdesign #architecture #eventsourcing #backend #shorts

**Thumbnail prompt for ChatGPT:**
> Vertical 9:16 image, 1080x1920. Near-black background. "Keep every change" in large bold white letters. One central illustration of a vertical stack of four small event blocks with a blue line through them, ending in one coral block. Flat design, high contrast, lots of negative space. No people, no logos, no real brand names, no emojis.

## ARCH 16. arch-saga-transactions: Saga pattern

**Title:** Saga pattern: undo steps when one service fails

**Description:**
An order touches three services, and no single transaction spans them all. A saga runs each step with its own undo, and when one step fails it runs the undos in reverse, like refunding a card and cancelling the order. Design the undo for each step before you write any code.

#systemdesign #architecture #saga #distributedsystems #shorts

**Thumbnail prompt for ChatGPT:**
> Vertical 9:16 image, 1080x1920. Near-black background. "Undo in reverse" in large bold white letters. One central illustration of three blue step blocks in a row with a coral arrow curving back from the last block to the first. Flat design, high contrast, lots of negative space. No people, no logos, no real brand names, no emojis.

## ARCH 17. arch-leader-election: Leader election

**Title:** Leader election: only one copy does the job

**Description:**
Three copies of a job scheduler each send the nightly report, so customers get three emails. Leader election lets exactly one copy hold a lock and do the once-only work, and the lock expires if the leader crashes. Give each leader a term number so storage can refuse writes from an old leader.

#systemdesign #architecture #leaderelection #distributedsystems #shorts

**Thumbnail prompt for ChatGPT:**
> Vertical 9:16 image, 1080x1920. Near-black background. "Exactly one leader" in large bold white letters. One central illustration of three small square nodes with one blue-outlined node holding a lock icon drawn from simple shapes. Flat design, high contrast, lots of negative space. No people, no logos, no real brand names, no emojis.

## ARCH 18. arch-backpressure: Backpressure

**Title:** Backpressure: why full queues must say slow down

**Description:**
A fast producer keeps sending work to a slow consumer until memory fills and the process crashes. Backpressure means a bounded queue that refuses work when full, so the producer waits or gets a busy answer, and the consumer pulls only what it can finish. A bigger queue only delays the crash.

#systemdesign #architecture #backpressure #queue #shorts

**Thumbnail prompt for ChatGPT:**
> Vertical 9:16 image, 1080x1920. Near-black background. "Slow down" in large bold white letters. One central illustration of a row of five slots with four filled in blue and the last one coral, with a blue arrow pointing back toward the sender. Flat design, high contrast, lots of negative space. No people, no logos, no real brand names, no emojis.

## ARCH 19. arch-service-discovery: Service discovery

**Title:** Service discovery: find services by name

**Description:**
A fixed address for a service breaks as soon as it moves to a new machine. Service discovery has each copy register with a registry, which returns the live copies, and drops any copy that stops sending heartbeats. Caches of the list must expire so dead copies do not linger.

#systemdesign #architecture #servicediscovery #devops #shorts

**Thumbnail prompt for ChatGPT:**
> Vertical 9:16 image, 1080x1920. Near-black background. "Find by name" in large bold white letters. One central illustration of a registry box in the middle with thin blue lines to three small service boxes, one of them coral and dimmed. Flat design, high contrast, lots of negative space. No people, no logos, no real brand names, no emojis.

## ARCH 20. arch-observability: Logs, metrics and traces

**Title:** Logs, metrics, traces: find the slow part

**Description:**
When checkout is slow, thousands of log lines from many services do not show which call was slow. Logs say what happened, metrics say how much and since when, and traces show where the time went across services. Tie them together with one request id that every service writes into its logs.

#systemdesign #architecture #observability #monitoring #shorts

**Thumbnail prompt for ChatGPT:**
> Vertical 9:16 image, 1080x1920. Near-black background. "Find the slow part" in large bold white letters. One central illustration of a horizontal trace bar chart with three blue bars and one long coral bar. Flat design, high contrast, lots of negative space. No people, no logos, no real brand names, no emojis.
