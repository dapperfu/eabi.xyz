# BBClone page pixel

Every HTML page on this site includes one tracking image for BBClone at https://bbclone.eabi.xyz. The image is a 1×1 transparent PNG. Requesting it is what records the view. There is no script to add.

## How a view is recorded

The browser requests:

https://bbclone.eabi.xyz/pixel/eabi/<page>/pixel.png

`eabi` is this project's slug. `<page>` is that page's title. BBClone stores the view as `eabi: <page>`.

Example: https://bbclone.eabi.xyz/pixel/llvm/Getting%20Started/pixel.png is stored as `llvm: Getting Started`.

The server turns that path into the stored name. Build the path only. Do not add a query string, a cache-buster, or the `eabi: <page>` text itself.

Encode each segment on its own. Spaces are `%20`. Encode `&` as `%26` and `#` as `%23`. Leave the slashes in `/pixel/eabi/<page>/pixel.png` unencoded. If a title contains `/`, replace that slash with ` - ` before encoding. A title that is only `.` or `..` cannot be used. Keep the title under 180 bytes.

## Where the image goes

Put the image in the HTML the browser receives, as the last element inside `<body>`. The footer, page content, and page scripts come first. The only markup after the image is the closing tags:

<img src="https://bbclone.eabi.xyz/pixel/eabi/Getting%20Started/pixel.png" width="1" height="1" alt="">
</body>
</html>

Use the real page title in the URL. `width="1"` and `height="1"` stay as written, and `alt` stays empty.

If the site has a shared layout, add the image there once, at the end of `<body>`, with the current page's title. Pages that use the layout do not get a second image. A page with its own full HTML document gets the image at the end of that document.

Add the image only on pages that render HTML. Leave API, XML, image, and file responses unchanged.

## Checklist

1. Set `eabi` to this project's slug and use that slug on every page.
2. Set `<page>` from the page title shown in `<title>` or the page's main heading, using the same title the page already displays.
3. Percent-encode that title as one path segment.
4. Insert the image as the last element inside `<body>`, immediately before `</body>`.
5. Leave the response free of a second pixel and free of any query string on the pixel URL.
