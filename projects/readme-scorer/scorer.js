/**
 * README First Impression Scorer - Scoring Logic (JavaScript)
 * Mirrors the Python scorer.py implementation for browser use.
 * All 20 criteria from SCORING-STANDARDS.md v1.0
 */

const Scorer = {

// ---------------------------------------------------------------------------
// Helpers
// ---------------------------------------------------------------------------

firstNChars: function(text, n) {
    return text.substring(0, n);
},

firstNLines: function(text, n) {
    return text.split('\n').slice(0, n);
},

countInfoElements: function(lines) {
    var text = lines.join('\n');
    var count = 0;
    if (/^#\s+/m.test(text)) count++;
    if (/^##?\s+/m.test(text)) count++;
    if (/```/.test(text)) count++;
    if (/!\[.*?\]\(.*?\)/.test(text)) count++;
    if (/^\s*[-*+]\s+\*\*?[^*]+\*\*?/m.test(text)) count++;
    return count;
},

// ---------------------------------------------------------------------------
// Dimension 1: First-Screen Appeal
// ---------------------------------------------------------------------------

scoreTitle: function(text) {
    var lines = text.trim().split('\n');
    var titleLine = '';
    for (var i = 0; i < lines.length; i++) {
        if (/^#\s/.test(lines[i]) && !/^##\s/.test(lines[i])) {
            titleLine = lines[i];
            break;
        }
    }
    if (!titleLine) return { score: 0.0, remark: '无 H1 标题' };
    
    var titleText = titleLine.replace(/^#\s*/, '').trim();
    var hasSeparator = /[—\-–:：]/.test(titleText);
    var hasEmoji = /[📝🔧🛠⚡🚀📊📋🎯🖥💻🧰📦🔍🧪📄🔗📁🗂💾⚙📐📏🔬📈📉🎨🖌]/.test(titleText);
    
    var subtitle = '';
    for (var i = 0; i < lines.length; i++) {
        if (/^#\s/.test(lines[i]) && !/^##\s/.test(lines[i])) {
            for (var j = i+1; j < Math.min(i+5, lines.length); j++) {
                if (lines[j].trim()) {
                    subtitle = lines[j].trim();
                    break;
                }
            }
            break;
        }
    }
    var hasSubtitle = subtitle.length > 10 && !/^#/.test(subtitle);
    var isDescriptive = titleText.length > 5 && (hasSeparator || hasSubtitle || hasEmoji);
    
    if (isDescriptive && hasSubtitle)
        return { score: 1.0, remark: '标题明确，有副标题说明用途: "' + titleText.substring(0, 50) + '"' };
    else if (isDescriptive)
        return { score: 0.5, remark: '标题有意义但缺少有效副标题: "' + titleText.substring(0, 50) + '"' };
    else
        return { score: 0.0, remark: '标题不够明确: "' + titleText.substring(0, 50) + '"' };
},

scorePainHook: function(text) {
    var first500 = this.firstNChars(text, 500);
    var painKeywords = ['再也不用', '你是不是', '痛点', '麻烦', '费时', '繁琐', '重复',
        '头疼', '困扰', 'struggle', 'pain', 'annoying', 'tedious', 'boring',
        'tired of', 'enough of', 'stop wasting', 'manually'];
    var matched = painKeywords.filter(function(kw) {
        return first500.toLowerCase().indexOf(kw.toLowerCase()) !== -1;
    });
    var scenarioRe = /(当[^。]*时|每次[^。]*都|如果你[^。]*|when[^.]*you|if[^.]*you|after[^.]*you)/i;
    var hasScenario = scenarioRe.test(first500);
    
    if (matched.length >= 2 || (matched.length >= 1 && hasScenario))
        return { score: 1.0, remark: '痛点明确（匹配 ' + matched.length + ' 个关键词）' };
    else if (matched.length >= 1 || hasScenario)
        return { score: 0.5, remark: '提到问题但不够具体' };
    else
        return { score: 0.0, remark: '未发现痛点描述' };
},

scoreQuickstartVisible: function(text) {
    var lines = text.split('\n');
    var qsPatterns = ['快速开始', 'Quick Start', '快速上手', '安装', 'Usage',
        '使用', 'Getting Started', 'Installation', '运行', '试用'];
    var qsPos = -1;
    for (var i = 0; i < lines.length; i++) {
        var stripped = lines[i].trim();
        if (/^##\s/.test(stripped)) {
            for (var p = 0; p < qsPatterns.length; p++) {
                if (stripped.toLowerCase().indexOf(qsPatterns[p].toLowerCase()) !== -1) {
                    qsPos = i;
                    break;
                }
            }
            if (qsPos !== -1) break;
        }
    }
    if (qsPos === -1) return { score: 0.0, remark: '未找到 Quick Start 段落' };
    
    var qsSection = lines.slice(qsPos, qsPos + 15).join('\n');
    var hasCommand = /```/.test(qsSection);
    
    if (qsPos <= 10 && hasCommand)
        return { score: 1.0, remark: 'Quick Start 在顶部附近（第 ' + (qsPos+1) + ' 行），包含可执行命令' };
    else if (qsPos <= 20)
        return { score: 0.5, remark: 'Quick Start 位置靠下（第 ' + (qsPos+1) + ' 行）' };
    else
        return { score: 0.3, remark: 'Quick Start 位置太深（第 ' + (qsPos+1) + ' 行）' };
},

scoreScreenshot: function(text) {
    var images = text.match(/!\[.*?\]\(.*?\)/g);
    if (!images) return { score: 0.0, remark: '无截图或图示' };
    
    var firstImgPos = text.indexOf(images[0]);
    var linesBefore = text.substring(0, firstImgPos).split('\n').length - 1;
    
    if (linesBefore <= 30)
        return { score: 1.0, remark: '有截图/图示，放在顶部附近（第 ' + (linesBefore+1) + ' 行，共 ' + images.length + ' 张）' };
    else
        return { score: 0.5, remark: '有截图但位置靠后（第 ' + (linesBefore+1) + ' 行）' };
},

scoreInfoDensity: function(text) {
    var first40 = this.firstNLines(text, 40);
    var count = this.countInfoElements(first40);
    if (count >= 4)
        return { score: 1.0, remark: '首屏信息丰富（' + count + ' 个信息元）' };
    else if (count >= 2)
        return { score: 0.5, remark: '首屏信息密度一般（' + count + ' 个信息元）' };
    else
        return { score: 0.0, remark: '首屏信息太少（' + count + ' 个信息元）' };
},

// ---------------------------------------------------------------------------
// Dimension 2: Structure Clarity
// ---------------------------------------------------------------------------

scoreInfoHierarchy: function(text) {
    var lines = text.split('\n');
    var summaryMarkers = ['核心功能', '主要特性', 'Capabilities at a glance', '功能亮点',
        'What is', 'Overview', '概览', '亮点'];
    var found = false;
    for (var i = 0; i < lines.length; i++) {
        var s = lines[i].trim();
        if (/^##\s/.test(s)) {
            for (var m = 0; m < summaryMarkers.length; m++) {
                if (s.toLowerCase().indexOf(summaryMarkers[m].toLowerCase()) !== -1) {
                    found = true;
                    break;
                }
            }
            if (found) break;
        }
    }
    if (found) return { score: 1.0, remark: '有核心功能摘要分层' };
    var h2Count = lines.filter(function(l) { return /^##\s/.test(l.trim()); }).length;
    if (h2Count >= 3)
        return { score: 0.5, remark: '有分层但缺少显式的核心功能摘要' };
    else
        return { score: 0.0, remark: '缺少信息层次' };
},

scoreQsPosition: function(text) {
    var lines = text.split('\n');
    var qsPatterns = ['快速开始', 'Quick Start', '快速上手', 'Getting Started'];
    var firstH2 = -1, firstQS = -1;
    for (var i = 0; i < lines.length; i++) {
        var s = lines[i].trim();
        if (/^##\s/.test(s)) {
            if (firstH2 === -1) firstH2 = i;
            for (var p = 0; p < qsPatterns.length; p++) {
                if (s.toLowerCase().indexOf(qsPatterns[p].toLowerCase()) !== -1) {
                    firstQS = i;
                    break;
                }
            }
            if (firstH2 !== -1 && firstQS !== -1) break;
        }
    }
    if (firstQS === -1) return { score: 0.0, remark: '无 Quick Start 段落' };
    if (firstQS === firstH2)
        return { score: 1.0, remark: 'Quick Start 是第一个二级标题' };
    else
        return { score: 0.5, remark: 'Quick Start 存在但不是第一个二级标题（第 ' + (firstQS+1) + ' 行）' };
},

scoreExamplesWithOutput: function(text) {
    var codeBlocks = text.match(/```\w*\n[\s\S]*?```/g);
    if (!codeBlocks) return { score: 0.0, remark: '无代码示例' };
    var hasOutput = /#\s*(输出|Output|result|=>)/i.test(text);
    if (codeBlocks.length >= 2 && hasOutput)
        return { score: 1.0, remark: '有 ' + codeBlocks.length + ' 个代码块，包含示例输出' };
    else if (codeBlocks.length >= 1)
        return { score: 0.5, remark: '有 ' + codeBlocks.length + ' 个代码块，但无示例输出' };
    else
        return { score: 0.0, remark: '无使用示例' };
},

scoreFileStructure: function(text) {
    var lines = text.split('\n');
    var treeLines = lines.filter(function(l) { return /├──|└──|──/.test(l); });
    if (treeLines.length === 0) return { score: 0.0, remark: '无文件结构说明' };
    var hasDesc = treeLines.some(function(l) { return l.split('──').length >= 2 && /#/.test(l); });
    if (treeLines.length <= 15 && hasDesc)
        return { score: 1.0, remark: '文件结构简洁（' + treeLines.length + ' 行），有关键文件说明' };
    else if (treeLines.length <= 15)
        return { score: 0.5, remark: '有文件结构但缺少说明（' + treeLines.length + ' 行）' };
    else
        return { score: 0.3, remark: '文件结构过于详细（' + treeLines.length + ' 行）' };
},

// ---------------------------------------------------------------------------
// Dimension 3: Credibility
// ---------------------------------------------------------------------------

scoreTestVerification: function(text) {
    var testKeywords = ['test', '验证', '测试', 'CI', 'pytest', 'unittest',
        'spec', 'coverage', '集成', '端到端', 'e2e'];
    var matched = testKeywords.filter(function(kw) {
        return text.toLowerCase().indexOf(kw) !== -1;
    });
    var hasBadge = /!\[.*?\]\(https?:\/\/.*?(?:github\.com\/.*?\/actions|ci|codecov|coveralls)\)/i.test(text);
    if (hasBadge) return { score: 1.0, remark: '有 CI 状态徽章' };
    else if (matched.length >= 2)
        return { score: 1.0, remark: '提及测试/验证（匹配 ' + matched.length + ' 个关键词）' };
    else if (matched.length >= 1)
        return { score: 0.5, remark: '简单提及测试（匹配 1 个关键词）' };
    else
        return { score: 0.0, remark: '未提及测试或验证' };
},

scoreTraceRecord: function(text) {
    var hasRef = /TRACE\.md|溯源|来源记录|traceability/i.test(text);
    // In browser we can't check filesystem, so we check if README mentions TRACE.md
    if (hasRef) return { score: 1.0, remark: 'README 引用 TRACE.md' };
    else return { score: 0.5, remark: '无法检查文件系统，假设有 TRACE.md 或需手动确认' };
},

scoreLicense: function(text) {
    var licenseKeywords = ['License', 'MIT', 'Apache', '许可', 'LICENSE',
        'GPL', 'BSD', '开源协议', 'Apache-2.0', 'MIT License'];
    var matched = licenseKeywords.filter(function(kw) { return text.indexOf(kw) !== -1; });
    var hasLink = /\[.*?license.*?\]\(.*?\)|\[.*?许可.*?\]\(.*?\)/i.test(text);
    if (matched.length >= 2 || hasLink)
        return { score: 1.0, remark: '明确提及许可协议（匹配 ' + matched.length + ' 个关键词）' };
    else if (matched.length >= 1)
        return { score: 0.5, remark: '提及许可但不完整' };
    else
        return { score: 0.0, remark: '未提及许可协议' };
},

scoreMaintainerInfo: function(text) {
    var keywords = ['维护', 'Maintainer', '作者', '参与', 'Contributor', 'maintainer', '参与居民', '维护人'];
    var matched = keywords.filter(function(kw) { return text.toLowerCase().indexOf(kw.toLowerCase()) !== -1; });
    var hasStatus = /维护[状中]|active|maintain|当前状态|status/i.test(text);
    if (matched.length >= 2 && hasStatus)
        return { score: 1.0, remark: '列出维护人且含维护状态（匹配 ' + matched.length + ' 个关键词）' };
    else if (matched.length >= 1)
        return { score: 0.5, remark: '提及维护人但无维护状态' };
    else
        return { score: 0.0, remark: '无维护人信息' };
},

// ---------------------------------------------------------------------------
// Dimension 4: Discoverability
// ---------------------------------------------------------------------------

scoreSearchKeywords: function(text) {
    var lines = text.split('\n');
    var titleText = '';
    for (var i = 0; i < Math.min(10, lines.length); i++) {
        if (/^#/.test(lines[i])) {
            titleText += ' ' + lines[i].replace(/^#+\s*[📝🔧🛠⚡🚀📊📋🎯🖥💻🧰📦🔍🧪📄🔗📁🗂💾⚙📐📏🔬📈📉🎨🖌]?\s*/, '');
        }
    }
    var meaningful = /[a-zA-Z]{3,}/.test(titleText) || /[\u4e00-\u9fff]{2,}/.test(titleText);
    var scenarioTerms = ['tool', '工具', 'cli', 'generator', 'viewer', 'parser',
        'formatter', 'validator', 'checker', 'analyzer', 'scanner'];
    var hasTerm = scenarioTerms.some(function(t) { return titleText.toLowerCase().indexOf(t) !== -1; });
    if (meaningful && hasTerm)
        return { score: 1.0, remark: '标题含场景关键词和大类标记' };
    else if (meaningful)
        return { score: 0.5, remark: '标题有意义但缺少场景/工具类型关键词' };
    else
        return { score: 0.0, remark: '标题缺少可搜索关键词' };
},

scoreBackground: function(text) {
    var bgKeywords = ['为什么', '背景', 'Why', 'Motivation', '适用场景', '由来', '初衷', 'problem'];
    var lines = text.split('\n');
    var hasSection = false;
    for (var i = 0; i < lines.length; i++) {
        var s = lines[i].trim();
        if (/^##\s/.test(s)) {
            for (var k = 0; k < bgKeywords.length; k++) {
                if (s.toLowerCase().indexOf(bgKeywords[k].toLowerCase()) !== -1) {
                    hasSection = true;
                    break;
                }
            }
            if (hasSection) break;
        }
    }
    var hasStory = /(有一次|有一天|之前我在|I was|I used to|In my)/i.test(text.substring(0, 500));
    if (hasSection && hasStory)
        return { score: 1.0, remark: '有专设背景段落且含具体场景故事' };
    else if (hasSection)
        return { score: 0.5, remark: '有背景段落但不够具体' };
    else if (hasStory)
        return { score: 0.5, remark: '文中含场景描述但无专设背景段落' };
    else
        return { score: 0.0, remark: '无背景说明' };
},

scoreOutsideReadable: function(text) {
    var internalTerms = ['小镇', '居民', 'agent', '智能体', '多智能体', '社会模拟', '能量', '账本', '20-agent'];
    var totalCount = 0;
    var lowerText = text.toLowerCase();
    for (var i = 0; i < internalTerms.length; i++) {
        var re = new RegExp(internalTerms[i].toLowerCase().replace(/[.*+?^${}()|[\]\\]/g, '\\$&'), 'g');
        var matches = lowerText.match(re);
        if (matches) totalCount += matches.length;
    }
    var totalWords = text.split(/\s+/).length;
    var density = totalCount / Math.max(totalWords, 1) * 100;
    if (density < 0.5)
        return { score: 1.0, remark: '内部术语密度低（' + density.toFixed(1) + '%），外部可读' };
    else if (density < 2)
        return { score: 0.5, remark: '包含少量内部术语（密度 ' + density.toFixed(1) + '%），大部分可理解' };
    else
        return { score: 0.0, remark: '内部术语密度高（' + density.toFixed(1) + '%），依赖内部语境' };
},

// ---------------------------------------------------------------------------
// Dimension 5: Format Quality
// ---------------------------------------------------------------------------

scoreSectionHeaders: function(text) {
    var lines = text.split('\n');
    var h2 = lines.filter(function(l) { return /^##\s/.test(l.trim()) && !/^###\s/.test(l.trim()); }).length;
    var h3 = lines.filter(function(l) { return /^###\s/.test(l.trim()); }).length;
    var totalHeaders = h2 + h3;
    var paras = lines.filter(function(l) { return l.trim() && !/^#/.test(l) && !/^```/.test(l); });
    var avgLen = paras.length > 0 ? paras.reduce(function(sum, l) { return sum + l.length; }, 0) / paras.length : 0;
    if (totalHeaders >= 4 && avgLen <= 300)
        return { score: 1.0, remark: '标题层次清晰（' + totalHeaders + ' 个二级/三级标题），段落长度适中' };
    else if (totalHeaders >= 2)
        return { score: 0.5, remark: '有标题但层次偏少（' + totalHeaders + ' 个）' };
    else
        return { score: 0.0, remark: '分段标题不足（' + totalHeaders + ' 个）' };
},

scoreCodeLang: function(text) {
    var codeBlocks = text.match(/```(\w*)/g);
    if (!codeBlocks) return { score: 1.0, remark: '无代码块（该项不适用，默认通过）' };
    var total = codeBlocks.length;
    var labeled = codeBlocks.filter(function(c) { return c.replace('```', '').trim(); }).length;
    var ratio = labeled / total;
    if (ratio >= 0.9)
        return { score: 1.0, remark: '代码块语言标识完整（' + labeled + '/' + total + '）' };
    else if (ratio >= 0.5)
        return { score: 0.5, remark: '部分代码块缺语言标识（' + labeled + '/' + total + '）' };
    else
        return { score: 0.0, remark: '大部分代码块缺语言标识（' + labeled + '/' + total + '）' };
},

scoreLinks: function(text) {
    var links = text.match(/\[(.*?)\]\(.*?\)/g);
    if (!links) return { score: 0.5, remark: '无链接（中性）' };
    var malformed = text.match(/\[[^\]]+\]\(\s*\)/g);
    if (malformed) return { score: 0.5, remark: '有 ' + malformed.length + ' 个空链接' };
    return { score: 1.0, remark: '链接格式正确（共 ' + links.length + ' 个链接）' };
},

scoreComparisonVerify: function(text) {
    var markers = ['验证', '对比', 'comparison', 'verification', '证据', 'evidence',
        'before', 'after', '实验结果', 'benchmark', '性能对比', 'vs', 'versus', '测试报告', '测试结果'];
    var matched = markers.filter(function(kw) { return text.toLowerCase().indexOf(kw.toLowerCase()) !== -1; });
    var hasTable = /\|.*\|.*\|\n\|[-\s:|]+\|/.test(text);
    if (matched.length >= 2 && hasTable)
        return { score: 1.0, remark: '有验证报告和对比表格（匹配 ' + matched.length + ' 个关键词）' };
    else if (matched.length >= 1)
        return { score: 0.5, remark: '简单提及验证（匹配 ' + matched.length + ' 个关键词）' };
    else
        return { score: 0.0, remark: '无对比验证信息' };
},

// ---------------------------------------------------------------------------
// Main scoring function
// ---------------------------------------------------------------------------

score: function(text) {
    var dims = {
        '第一屏吸引力': { items: [
            { code: '1.1', name: '标题明确', result: this.scoreTitle(text) },
            { code: '1.2', name: '痛点钩子', result: this.scorePainHook(text) },
            { code: '1.3', name: 'Quick Start 可见', result: this.scoreQuickstartVisible(text) },
            { code: '1.4', name: '截图/图示', result: this.scoreScreenshot(text) },
            { code: '1.5', name: '首屏信息密度', result: this.scoreInfoDensity(text) }
        ], max: 5.0 },
        '结构清晰度': { items: [
            { code: '2.1', name: '信息层次', result: this.scoreInfoHierarchy(text) },
            { code: '2.2', name: 'Quick Start 位置', result: this.scoreQsPosition(text) },
            { code: '2.3', name: '使用示例带输出', result: this.scoreExamplesWithOutput(text) },
            { code: '2.4', name: '文件结构简洁', result: this.scoreFileStructure(text) }
        ], max: 4.0 },
        '可信度': { items: [
            { code: '3.1', name: '测试/验证说明', result: this.scoreTestVerification(text) },
            { code: '3.2', name: '溯源记录', result: this.scoreTraceRecord(text) },
            { code: '3.3', name: '许可协议', result: this.scoreLicense(text) },
            { code: '3.4', name: '维护人信息', result: this.scoreMaintainerInfo(text) }
        ], max: 4.0 },
        '可发现性': { items: [
            { code: '4.1', name: '搜索关键词覆盖', result: this.scoreSearchKeywords(text) },
            { code: '4.2', name: '背景说明', result: this.scoreBackground(text) },
            { code: '4.3', name: '脱离小镇语境可读', result: this.scoreOutsideReadable(text) }
        ], max: 3.0 },
        '格式规范': { items: [
            { code: '5.1', name: '分段标题', result: this.scoreSectionHeaders(text) },
            { code: '5.2', name: '代码块语言标识', result: this.scoreCodeLang(text) },
            { code: '5.3', name: '链接可用', result: this.scoreLinks(text) },
            { code: '5.4', name: '对比验证维度', result: this.scoreComparisonVerify(text) }
        ], max: 4.0 }
    };
    
    var allItems = [];
    var total = 0;
    var maxTotal = 20;
    
    for (var dim in dims) {
        var dimScore = 0;
        dims[dim].items.forEach(function(item) {
            dimScore += item.result.score;
            allItems.push(item);
        });
        dims[dim].dimScore = dimScore;
        total += dimScore;
    }
    
    var pct = total / maxTotal * 100;
    var grade = 'D';
    if (pct >= 90) grade = 'A+';
    else if (pct >= 80) grade = 'A';
    else if (pct >= 70) grade = 'B+';
    else if (pct >= 60) grade = 'B';
    else if (pct >= 50) grade = 'C';
    
    return {
        dimensions: dims,
        items: allItems,
        total: total,
        maxTotal: maxTotal,
        grade: grade
    };
}

};

// Export for Node.js or make global for browser
if (typeof module !== 'undefined' && module.exports) {
    module.exports = Scorer;
}
