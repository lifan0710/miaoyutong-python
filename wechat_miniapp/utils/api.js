// 延迟获取 app 实例，确保 App() 已初始化
function app() { return getApp() }

module.exports = {
  get: (url) => app().get(url),
  post: (url, data) => app().post(url, data),
  put: (url, data) => app().put(url, data),
}
