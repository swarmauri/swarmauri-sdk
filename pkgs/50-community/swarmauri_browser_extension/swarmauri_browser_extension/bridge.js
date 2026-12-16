// Load into an extension's isolated world for a user-selected tab.
// The extension host supplies the authenticated channel and selected tab ID.
export function createHandler(selectedTabId) {
  const elements = new Map();
  function execute(action, args) {
    switch (action) {
      case "navigate": {
        const url = new URL(args.url, location.href);
        if (url.origin !== location.origin || !["http:", "https:"].includes(url.protocol)) {
          throw Error("Select the new origin in the browser");
        }
        location.assign(url);
        return null;
      }
      case "get_title": return document.title;
      case "get_text": return document.body.innerText;
      case "snapshot": {
        elements.clear();
        return Array.from(document.querySelectorAll("input,textarea,button,a,select"))
          .filter(el => el.getClientRects().length)
          .map(el => {
            const ref = crypto.randomUUID();
            elements.set(ref, el);
            return {ref, name: el.getAttribute("aria-label") || el.innerText || el.placeholder || ""};
          });
      }
      case "click":
      case "fill": {
        const el = elements.get(args.ref);
        if (!el?.isConnected) throw Error("Stale element");
        if (action === "click") el.click();
        else {
          el.value = args.value;
          el.dispatchEvent(new Event("input", {bubbles:true}));
        }
        return null;
      }
      default: throw Error("Unsupported action");
    }
  }
  return ({id, tabId, action, arguments: args}) => {
    try {
      if (tabId !== selectedTabId) throw Error("Unexpected tab");
      return {id, result: execute(action, args)};
    } catch (error) {
      return {id, error: error.message};
    }
  };
}
