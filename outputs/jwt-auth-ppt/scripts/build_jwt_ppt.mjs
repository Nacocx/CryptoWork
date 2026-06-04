import { createRequire } from "node:module";

const require = createRequire(import.meta.url);
const pptxgen = require("/Users/nax/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/pptxgenjs");

const pptx = new pptxgen();
pptx.layout = "LAYOUT_WIDE";
pptx.author = "CryptoWork";
pptx.subject = "现代密码学密码小作品";
pptx.title = "JWT 身份认证系统";
pptx.company = "计算机与软件工程学院";
pptx.lang = "zh-CN";
pptx.theme = {
  headFontFace: "Microsoft YaHei",
  bodyFontFace: "Microsoft YaHei",
  lang: "zh-CN",
};

const OUT = "/Users/nax/Code/CryptoWork/outputs/jwt-auth-ppt/output/JWT身份认证系统-现代密码学小作品.pptx";
const UI_SHOT = "/Users/nax/Code/CryptoWork/outputs/jwt-auth-ppt/assets/jwt-ui.png";

const W = 13.333;
const H = 7.5;
const C = {
  ink: "172033",
  muted: "61708A",
  line: "D9E0EC",
  bg: "F5F7FB",
  panel: "FFFFFF",
  green: "126F63",
  green2: "0D554C",
  rust: "B84A34",
  yellow: "F3B23C",
  blue: "285E8E",
  dark: "101828",
};

function addBg(slide, title, kicker = "现代密码学 · 密码小作品") {
  slide.background = { color: C.bg };
  slide.addShape(pptx.ShapeType.rect, { x: 0, y: 0, w: W, h: 0.58, fill: { color: C.green }, line: { color: C.green } });
  slide.addText(kicker, { x: 0.56, y: 0.18, w: 5.2, h: 0.22, fontSize: 8.5, color: "E9F7F2", bold: true, margin: 0 });
  slide.addText("JWT 身份认证系统", { x: 10.25, y: 0.18, w: 2.7, h: 0.22, fontSize: 8.5, color: "E9F7F2", align: "right", margin: 0 });
  if (title) {
    slide.addText(title, { x: 0.64, y: 0.86, w: 9.4, h: 0.42, fontSize: 24, bold: true, color: C.ink, margin: 0 });
    slide.addShape(pptx.ShapeType.line, { x: 0.64, y: 1.42, w: 12.05, h: 0, line: { color: C.line, width: 1 } });
  }
}

function addFooter(slide, page) {
  slide.addText(`PAGE ${page}`, { x: 11.85, y: 7.05, w: 0.9, h: 0.18, fontSize: 7.5, color: C.muted, align: "right", margin: 0 });
}

function card(slide, x, y, w, h, title, body, accent = C.green) {
  slide.addShape(pptx.ShapeType.roundRect, {
    x, y, w, h,
    rectRadius: 0.06,
    fill: { color: C.panel },
    line: { color: C.line, width: 0.8 },
  });
  slide.addShape(pptx.ShapeType.rect, { x, y, w: 0.08, h, fill: { color: accent }, line: { color: accent } });
  slide.addText(title, { x: x + 0.25, y: y + 0.18, w: w - 0.5, h: 0.28, fontSize: 13, bold: true, color: C.ink, margin: 0 });
  slide.addText(body, { x: x + 0.25, y: y + 0.62, w: w - 0.5, h: h - 0.72, fontSize: 10.5, color: C.muted, breakLine: false, fit: "shrink", valign: "top", margin: 0.02, breakLine: false });
}

function bullet(slide, items, x, y, w, h, opts = {}) {
  const runs = [];
  for (const item of items) {
    runs.push({ text: item, options: { bullet: { type: "ul" }, breakLine: true } });
  }
  slide.addText(runs, {
    x, y, w, h,
    fontSize: opts.fontSize ?? 13,
    color: opts.color ?? C.ink,
    breakLine: false,
    fit: "shrink",
    margin: 0.02,
    paraSpaceAfterPt: 6,
  });
}

function pill(slide, text, x, y, w, color) {
  slide.addShape(pptx.ShapeType.roundRect, { x, y, w, h: 0.42, rectRadius: 0.08, fill: { color }, line: { color } });
  slide.addText(text, { x, y: y + 0.1, w, h: 0.16, fontSize: 10, color: "FFFFFF", bold: true, align: "center", margin: 0 });
}

function arrow(slide, x1, y1, x2, y2, color = C.green) {
  slide.addShape(pptx.ShapeType.line, {
    x: x1, y: y1, w: x2 - x1, h: y2 - y1,
    line: { color, width: 1.5, beginArrowType: "none", endArrowType: "triangle" },
  });
}

// 1
{
  const s = pptx.addSlide();
  s.background = { color: C.bg };
  s.addShape(pptx.ShapeType.rect, { x: 0, y: 0, w: W, h: H, fill: { color: C.bg }, line: { color: C.bg } });
  s.addShape(pptx.ShapeType.rect, { x: 0, y: 0, w: 3.7, h: H, fill: { color: C.green }, line: { color: C.green } });
  s.addShape(pptx.ShapeType.rect, { x: 3.7, y: 0, w: 0.16, h: H, fill: { color: C.yellow }, line: { color: C.yellow } });
  s.addText("JWT", { x: 0.62, y: 0.66, w: 2.3, h: 0.65, fontSize: 38, bold: true, color: "FFFFFF", margin: 0 });
  s.addText("身份认证系统", { x: 4.45, y: 1.28, w: 6.8, h: 0.62, fontSize: 34, bold: true, color: C.ink, margin: 0 });
  s.addText("基于 Flask 后端、HTML 前端与 RSA-Sign 的 JWT 签名认证小作品", { x: 4.48, y: 2.08, w: 7.6, h: 0.32, fontSize: 15, color: C.muted, margin: 0 });
  s.addText("课程名称：现代密码学\n实验类型：上机\n实验日期：2026.6.4\n实验地点：6A-415", { x: 4.52, y: 4.85, w: 4.0, h: 1.1, fontSize: 13, color: C.ink, margin: 0, breakLine: false });
  card(s, 8.75, 4.55, 3.55, 1.55, "作品定位", "实现登录、JWT 签发、RSA 公钥验签、角色鉴权、Token 篡改检测与前端演示。", C.rust);
}

// 2
{
  const s = pptx.addSlide();
  addBg(s, "实验背景与报告模板对应");
  card(s, 0.7, 1.78, 3.75, 2.0, "实验目的", "深入理解现代密码学中非对称加密、哈希函数与数字签名技术的协同工作机制。", C.green);
  card(s, 4.72, 1.78, 3.75, 2.0, "实验要求", "设计并实现完整密码系统。本作品选择身份认证系统，使用 RSA + SHA-256 对 JWT 进行签名保护。", C.blue);
  card(s, 8.75, 1.78, 3.75, 2.0, "实验内容", "完成 Flask 后端、HTML 前端、登录鉴权接口、管理员权限接口、篡改检测与自动化测试。", C.rust);
  s.addText("模板栏目覆盖", { x: 0.72, y: 4.55, w: 2.1, h: 0.28, fontSize: 14, bold: true, color: C.ink, margin: 0 });
  pill(s, "实验名称", 0.72, 5.12, 1.35, C.green);
  pill(s, "目的要求", 2.35, 5.12, 1.35, C.blue);
  pill(s, "实验环境", 3.98, 5.12, 1.35, C.rust);
  pill(s, "实验内容", 5.61, 5.12, 1.35, C.green2);
  pill(s, "问题解决", 7.24, 5.12, 1.35, C.yellow);
  pill(s, "心得小结", 8.87, 5.12, 1.35, C.blue);
  arrow(s, 10.5, 5.33, 11.45, 5.33, C.green);
  s.addText("形成 PPT 展示与实验报告素材", { x: 11.52, y: 5.2, w: 1.25, h: 0.44, fontSize: 10.5, color: C.ink, margin: 0, fit: "shrink" });
  addFooter(s, 2);
}

// 3
{
  const s = pptx.addSlide();
  addBg(s, "系统目标与功能边界");
  s.addText("核心目标：让服务端签发的身份凭证可被验证、可被授权、可检测篡改。", { x: 0.72, y: 1.62, w: 10.6, h: 0.35, fontSize: 16, bold: true, color: C.green2, margin: 0 });
  bullet(s, [
    "登录成功后签发 JWT，Token 中包含 sub、name、role、iat、exp。",
    "JWT 使用 RSA 私钥签名，受保护接口使用 RSA 公钥验证签名。",
    "后端额外检查 exp，过期 Token 会被拒绝。",
    "根据 role 控制 /api/admin，普通用户无法访问管理员接口。",
    "前端可展示 Token / Payload / 接口响应，并支持一键篡改验证失败。"
  ], 0.88, 2.34, 5.75, 3.25, { fontSize: 13 });
  card(s, 7.1, 2.1, 2.2, 1.24, "身份认证", "确认用户是谁", C.green);
  card(s, 9.65, 2.1, 2.2, 1.24, "数字签名", "确认 Token 未被伪造", C.blue);
  card(s, 7.1, 4.0, 2.2, 1.24, "访问控制", "区分 admin/user", C.rust);
  card(s, 9.65, 4.0, 2.2, 1.24, "完整性", "Payload 被改即失败", C.yellow);
  addFooter(s, 3);
}

// 4
{
  const s = pptx.addSlide();
  addBg(s, "技术栈与实验环境");
  const rows = [
    ["类别", "选型", "作用"],
    ["后端", "Flask 3.x", "提供登录、鉴权、管理员接口"],
    ["前端", "HTML + CSS + JS", "登录表单、Token 展示、接口调用"],
    ["JWT", "RSA-Sign/jwt_rsa.py", "创建、解码、验证 JWT"],
    ["签名", "RSA + SHA-256", "私钥签名，公钥验签"],
    ["测试", "pytest", "验证登录、鉴权、篡改检测"],
  ];
  s.addTable(rows, {
    x: 0.78, y: 1.75, w: 7.3, h: 3.75,
    border: { color: C.line, width: 0.5 },
    fill: { color: C.panel },
    color: C.ink,
    fontSize: 11,
    margin: 0.08,
    autoFit: false,
    bold: false,
    valign: "mid",
    fit: "shrink",
  });
  card(s, 8.75, 1.75, 3.55, 1.12, "运行命令", "python3 RSA-Sign/app.py\nhttp://127.0.0.1:5000", C.green);
  card(s, 8.75, 3.25, 3.55, 1.12, "测试账号", "alice / alice123 / admin\nbob / bob123 / user", C.blue);
  card(s, 8.75, 4.75, 3.55, 1.12, "测试结果", "python3 -m pytest RSA-Sign/test_auth_app.py\n4 passed", C.rust);
  addFooter(s, 4);
}

// 5
{
  const s = pptx.addSlide();
  addBg(s, "系统架构");
  const y = 2.2;
  card(s, 0.75, y, 2.4, 1.35, "用户浏览器", "HTML 页面\nlocalStorage 保存 Token", C.blue);
  card(s, 4.35, y, 2.4, 1.35, "Flask 后端", "/api/login\n/api/me\n/api/admin", C.green);
  card(s, 7.95, y, 2.4, 1.35, "JWT 模块", "create_jwt\nverify_jwt\ndecode_jwt_unsafe", C.rust);
  card(s, 10.8, y, 1.75, 1.35, "RSA-Sign", "SHA-256\nRSA 签名", C.yellow);
  arrow(s, 3.18, y + 0.66, 4.26, y + 0.66, C.green);
  arrow(s, 6.78, y + 0.66, 7.86, y + 0.66, C.green);
  arrow(s, 10.38, y + 0.66, 10.72, y + 0.66, C.green);
  s.addText("Authorization: Bearer <token>", { x: 3.28, y: 3.05, w: 3.5, h: 0.22, fontSize: 9.5, color: C.muted, margin: 0 });
  s.addText("签发 / 验签", { x: 6.95, y: 3.05, w: 1.4, h: 0.22, fontSize: 9.5, color: C.muted, margin: 0 });
  s.addText("密钥运算", { x: 10.15, y: 3.05, w: 1.1, h: 0.22, fontSize: 9.5, color: C.muted, margin: 0 });
  bullet(s, [
    "前端不保存密码，只保存服务端签发的 JWT。",
    "后端不信任前端传来的 Payload，必须先验签再使用。",
    "角色权限由 Token 中的 role 与服务端检查共同完成。"
  ], 0.95, 4.82, 10.8, 1.05, { fontSize: 12 });
  addFooter(s, 5);
}

// 6
{
  const s = pptx.addSlide();
  addBg(s, "JWT 签名与验证原理");
  const x0 = 0.75;
  const boxes = [
    ["Header", "{\"alg\":\"RS256\",\"typ\":\"JWT\"}", C.blue],
    ["Payload", "{\"sub\":\"alice\",\"role\":\"admin\",\"exp\":...}", C.green],
    ["Signature", "RSA_private(SHA-256(header.payload))", C.rust],
  ];
  boxes.forEach((b, i) => {
    card(s, x0 + i * 4.1, 1.82, 3.38, 1.35, b[0], b[1], b[2]);
    if (i < 2) arrow(s, x0 + i * 4.1 + 3.45, 2.48, x0 + (i + 1) * 4.1 - 0.15, 2.48, C.green);
  });
  s.addText("签发阶段", { x: 0.82, y: 3.75, w: 1.4, h: 0.25, fontSize: 14, bold: true, color: C.green2, margin: 0 });
  bullet(s, [
    "将 Header 与 Payload 分别进行 Base64url 编码。",
    "拼接 signing_input = header_b64 + '.' + payload_b64。",
    "计算 SHA-256 哈希，并使用 RSA 私钥生成签名。"
  ], 1.05, 4.25, 5.4, 1.3, { fontSize: 12 });
  s.addText("验证阶段", { x: 7.05, y: 3.75, w: 1.4, h: 0.25, fontSize: 14, bold: true, color: C.rust, margin: 0 });
  bullet(s, [
    "重新计算 header.payload 的 SHA-256 哈希。",
    "使用 RSA 公钥验证签名是否匹配。",
    "检查 exp，确认 Token 未过期。"
  ], 7.28, 4.25, 5.0, 1.3, { fontSize: 12 });
  addFooter(s, 6);
}

// 7
{
  const s = pptx.addSlide();
  addBg(s, "认证流程");
  const steps = [
    ["1", "登录", "用户提交用户名和密码"],
    ["2", "签发", "后端校验成功后生成 Payload"],
    ["3", "签名", "RSA 私钥签名 header.payload"],
    ["4", "携带", "前端用 Bearer Token 请求接口"],
    ["5", "验签", "后端用 RSA 公钥验证 Token"],
    ["6", "授权", "检查 exp 与 role 后返回结果"],
  ];
  steps.forEach((st, i) => {
    const x = 0.75 + (i % 3) * 4.1;
    const y2 = 1.74 + Math.floor(i / 3) * 2.1;
    s.addShape(pptx.ShapeType.ellipse, { x, y: y2, w: 0.48, h: 0.48, fill: { color: i < 3 ? C.green : C.rust }, line: { color: i < 3 ? C.green : C.rust } });
    s.addText(st[0], { x, y: y2 + 0.12, w: 0.48, h: 0.14, fontSize: 11, bold: true, color: "FFFFFF", align: "center", margin: 0 });
    card(s, x + 0.65, y2 - 0.1, 2.85, 0.92, st[1], st[2], i < 3 ? C.green : C.rust);
    if (i !== 2 && i !== 5) arrow(s, x + 3.62, y2 + 0.34, x + 4.0, y2 + 0.34, C.green);
  });
  arrow(s, 11.1, 2.08, 11.1, 3.62, C.green);
  s.addText("关键点：Token 内容可以被前端解码查看，但不能被任意修改；任何修改都会导致签名验证失败。", { x: 0.8, y: 6.0, w: 11.4, h: 0.35, fontSize: 14, bold: true, color: C.green2, margin: 0 });
  addFooter(s, 7);
}

// 8
{
  const s = pptx.addSlide();
  addBg(s, "运行效果");
  s.addImage({ path: UI_SHOT, x: 0.78, y: 1.58, w: 5.2, h: 5.3 });
  card(s, 6.45, 1.78, 5.55, 1.1, "登录演示", "测试账号 alice 登录后，后端返回 JWT Token 与 Payload，前端展示身份、角色、签发时间和过期时间。", C.green);
  card(s, 6.45, 3.26, 5.55, 1.1, "接口演示", "/api/me 返回当前用户信息；/api/admin 仅允许 admin 角色访问。", C.blue);
  card(s, 6.45, 4.74, 5.55, 1.1, "篡改演示", "点击“篡改 Token”后再次访问受保护接口，后端返回 401，说明签名校验生效。", C.rust);
  addFooter(s, 8);
}

// 9
{
  const s = pptx.addSlide();
  addBg(s, "实验小结");
  bullet(s, [
    "完成了一个前后端一体的 JWT 身份认证系统，具备登录、签发、验签、授权和篡改检测能力。",
    "通过 RSA 私钥签名、公钥验签体现了非对称密码与哈希函数在数字签名中的配合。",
    "通过 exp 过期时间和 role 角色字段，将密码学凭证与应用层访问控制结合起来。",
    "问题与解决：原 JWT 模块只验证签名，不验证过期时间；后端在 verify_jwt 后补充 exp 检查。",
    "改进方向：生产环境应使用 HTTPS、密码哈希存储、数据库用户表、刷新 Token 与更严格的私钥保护。"
  ], 0.9, 1.72, 11.3, 3.0, { fontSize: 13 });
  card(s, 0.9, 5.28, 3.35, 1.0, "自动化测试", "登录成功、密码错误、Token 篡改、用户越权访问\n结果：4 passed", C.green);
  card(s, 4.75, 5.28, 3.35, 1.0, "课程要求对应", "身份认证系统 + RSA 数字签名 + SHA-256 完整性保护", C.blue);
  card(s, 8.6, 5.28, 3.35, 1.0, "展示材料", "README、Mermaid 流程图、可运行 Flask 前端、PPTX", C.rust);
  addFooter(s, 9);
}

await pptx.writeFile({ fileName: OUT });
console.log(OUT);
