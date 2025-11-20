import zipfile

from data.infra_const import ANIMALS_PROXY_ENDPOINT, TVM_NAME

manifest_json = """{
    "version": "1.0.0",
    "manifest_version": 3,
    "name": "Chrome Proxy",
    "permissions": [
        "proxy",
        "tabs",
        "unlimitedStorage",
        "storage",
        "webRequest",
        "webRequestAuthProvider"
    ],
    "host_permissions": [
        "<all_urls>"
    ],
    "background": {
        "service_worker": "background.js"
    },
    "minimum_chrome_version": "88.0.0"
}
"""


def get_background_js_script(animals_port, animals_ticket):
    background_js = """function setProxySettings(host, port) {
    return new Promise((resolve, reject) => {
        try {
            chrome.proxy.settings.set({
                value: {
                    mode: "fixed_servers",
                    rules: {
                        singleProxy: {
                            scheme: "http",
                            host: host,
                            port: port
                        },
                        bypassList: ["localhost"]
                    }
                },
                scope: "regular"
            }, () => {
                const err = chrome.runtime.lastError;
                if (err) {
                    reject(err); // вернёт ошибку
                } else {
                    resolve(true);
                }
            });
        } catch (e) {
            reject(e);
        }
    });
}

// Provide credentials for proxy authentication to avoid login prompt
chrome.webRequest.onAuthRequired.addListener(
    function(details, callback) {
        if (details.isProxy) {
            // Provide credentials immediately; do not block on storage/logging
            callback({ authCredentials: { username: "%s", password: "%s" } });
            return;
        }
        callback();
    },
    { urls: ["<all_urls>"] },
    ["asyncBlocking"]
);

(async () => {
    try {
        const setResult = await setProxySettings("%s", %d);
        console.log("set result:", setResult);
    } catch (e) {
        console.error("error:", e);
    }
})();
""" % (
        TVM_NAME,
        animals_ticket,
        ANIMALS_PROXY_ENDPOINT,
        int(animals_port),
    )
    return background_js


def get_auth_plugin(proxy_port, proxy_auth):
    pluginfile = 'proxy_auth_plugin.zip'
    with zipfile.ZipFile(pluginfile, 'w') as zp:
        zp.writestr('manifest.json', manifest_json)
        zp.writestr('background.js', get_background_js_script(proxy_port, proxy_auth))
    return pluginfile
