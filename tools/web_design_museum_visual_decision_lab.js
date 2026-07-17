    const VDL_SOURCE_PATHS=Object.freeze({
      charts:'UI UX Pro Max/Chart Selection.md',
      icons:'UI UX Pro Max/Icon Catalog.md',
      ux:'UI UX Pro Max/UX Guidelines.md',
      app:'UI UX Pro Max/Application Interface Guidelines.md',
      stacks:'UI UX Pro Max/Stack Guidance Index.md',
      motion:'Foundations/Accessible Motion.md'
    });
    const VDL_CHART_SOURCE_FIELDS=Object.freeze(["No","Data Type","Keywords","Best Chart Type","Secondary Options","When to Use","When NOT to Use","Data Volume Threshold","Color Guidance","Accessibility Grade","Accessibility Notes","A11y Fallback","Library Recommendation","Interactive Level"]);
    const VDL_ICON_SOURCE_FIELDS=Object.freeze(["No","Category","Icon Name","Keywords","Library","Import Code","Usage","Best For","Style"]);
    const VDL_CHART_RENDERERS=Object.freeze([
      c=>axisSvg(c,'M18 108 C42 92 48 50 72 64 S112 89 131 43 S160 48 171 19','trend labels'),
      c=>barSvg(c,[54,90,67,112,76,98,43],'ranked categories','vertical'),
      c=>donutSvg(c,'part-to-whole'),
      c=>scatterSvg(c,'correlation clusters'),
      c=>heatSvg(c,'hour by day matrix'),
      c=>mapSvg(c,'regional comparison'),
      c=>funnelSvg(c,'stage conversion'),
      c=>gaugeSvg(c,'target threshold'),
      c=>forecastSvg(c,'confidence band'),
      c=>anomalySvg(c,'highlighted outliers'),
      c=>treemapSvg(c,'nested area'),
      c=>sankeySvg(c,'flow volume'),
      c=>waterfallSvg(c,'additive change'),
      c=>radarSvg(c,'fixed attributes'),
      c=>candlestickSvg(c,'OHLC finance'),
      c=>networkSvg(c,'entity links'),
      c=>boxSvg(c,'distribution spread'),
      c=>bulletSvg(c,'compact target'),
      c=>waffleSvg(c,'percentage filled'),
      c=>sunburstSvg(c,'nested rings'),
      c=>treeSvg(c,'metric decomposition'),
      c=>surfaceSvg(c,'z-axis surface'),
      c=>streamSvg(c,'live monitoring'),
      c=>wordCloudSvg(c,'sentiment terms'),
      c=>processSvg(c,'event-log process')
    ]);
    const ICON_PATHS=Object.freeze({
      "list":'<path d="M4 7h16M4 12h16M4 17h16"/>',
      "arrow-left":'<path d="M19 12H5M12 5l-7 7 7 7"/>',
      "arrow-right":'<path d="M5 12h14M12 5l7 7-7 7"/>',
      "caret-down":'<path d="m6 9 6 6 6-6"/>',
      "caret-up":'<path d="m6 15 6-6 6 6"/>',
      "house":'<path d="m3 11 9-7 9 7v9h-6v-6H9v6H3Z"/>',
      "x":'<path d="M6 6l12 12M18 6 6 18"/>',
      "arrow-square-out":'<path d="M14 4h6v6M20 4l-9 9"/><path d="M20 14v5a1 1 0 0 1-1 1H5a1 1 0 0 1-1-1V5a1 1 0 0 1 1-1h5"/>',
      "plus":'<path d="M12 5v14M5 12h14"/>',
      "minus":'<path d="M5 12h14"/>',
      "trash":'<path d="M4 7h16M9 7V4h6v3M7 7l1 13h8l1-13M10 11v5M14 11v5"/>',
      "pencil-simple":'<path d="M4 20h4l11-11-4-4L4 16v4Z"/><path d="m13 7 4 4"/>',
      "floppy-disk":'<path d="M5 4h12l2 2v14H5Z"/><path d="M8 4v6h8V4M8 20v-6h8v6"/>',
      "download-simple":'<path d="M12 4v11M7 10l5 5 5-5M5 20h14"/>',
      "upload-simple":'<path d="M12 20V9M7 14l5-5 5 5M5 4h14"/>',
      "copy":'<rect x="8" y="8" width="11" height="11" rx="2"/><path d="M5 16H4a1 1 0 0 1-1-1V5a2 2 0 0 1 2-2h10a1 1 0 0 1 1 1v1"/>',
      "share":'<circle cx="18" cy="5" r="3"/><circle cx="6" cy="12" r="3"/><circle cx="18" cy="19" r="3"/><path d="m8.7 10.7 6.6-4.4M8.7 13.3l6.6 4.4"/>',
      "magnifying-glass":'<circle cx="10.5" cy="10.5" r="6"/><path d="m15 15 5 5"/>',
      "funnel":'<path d="M4 5h16l-6 7v6l-4 2v-8Z"/>',
      "gear":'<circle cx="12" cy="12" r="3"/><path d="M19 12a7 7 0 0 0-.1-1l2-1.5-2-3.5-2.5 1a8 8 0 0 0-1.8-1L14 3h-4l-.6 3a8 8 0 0 0-1.8 1L5.1 6l-2 3.5 2 1.5a7 7 0 0 0 0 2l-2 1.5 2 3.5 2.5-1a8 8 0 0 0 1.8 1l.6 3h4l.6-3a8 8 0 0 0 1.8-1l2.5 1 2-3.5-2-1.5c.1-.3.1-.7.1-1Z"/>',
      "check":'<path d="m5 12 4.5 4.5L19 7"/>',
      "check-circle":'<circle cx="12" cy="12" r="9"/><path d="m8 12 3 3 5-6"/>',
      "x-circle":'<circle cx="12" cy="12" r="9"/><path d="m9 9 6 6M15 9l-6 6"/>',
      "warning":'<path d="M12 3 2 20h20Z"/><path d="M12 9v5M12 17h.01"/>',
      "warning-circle":'<circle cx="12" cy="12" r="9"/><path d="M12 8v5M12 16h.01"/>',
      "info":'<circle cx="12" cy="12" r="9"/><path d="M12 11v6M12 7h.01"/>',
      "circle-notch":'<path d="M21 12a9 9 0 1 1-9-9"/>',
      "clock":'<circle cx="12" cy="12" r="9"/><path d="M12 7v5l4 2"/>',
      "envelope":'<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m4 7 8 6 8-6"/>',
      "chat-circle":'<path d="M21 11.5a8.5 8.5 0 0 1-11.6 7.9L4 21l1.6-5.1A8.5 8.5 0 1 1 21 11.5Z"/>',
      "phone":'<path d="M7 4h3l1.5 4-2 1.2a11 11 0 0 0 5.3 5.3l1.2-2 4 1.5v3a2 2 0 0 1-2.2 2A16 16 0 0 1 5 6.2 2 2 0 0 1 7 4Z"/>',
      "paper-plane-tilt":'<path d="M21 3 10 21l-2-8-6-4Z"/><path d="m10 13 11-10"/>',
      "bell":'<path d="M6 17h12l-2-3V9a4 4 0 0 0-8 0v5Z"/><path d="M10 20h4"/>',
      "user":'<circle cx="12" cy="8" r="4"/><path d="M4 21c1-5 4-7 8-7s7 2 8 7"/>',
      "users":'<circle cx="9" cy="8" r="3"/><circle cx="17" cy="9" r="2.5"/><path d="M3 20c1-4 3-6 6-6s5 2 6 6M14 15c3 .3 5 2 6 5"/>',
      "user-plus":'<circle cx="10" cy="8" r="4"/><path d="M3 21c1-5 4-7 7-7"/><path d="M17 10v8M13 14h8"/>',
      "sign-in":'<path d="M14 4h5v16h-5"/><path d="M4 12h11M11 8l4 4-4 4"/>',
      "sign-out":'<path d="M10 4H5v16h5"/><path d="M9 12h11M16 8l4 4-4 4"/>',
      "image":'<rect x="3" y="5" width="18" height="14" rx="2"/><circle cx="8" cy="10" r="2"/><path d="m21 16-5-5L6 19"/>',
      "video":'<rect x="3" y="6" width="13" height="12" rx="2"/><path d="m16 10 5-3v10l-5-3Z"/>',
      "play":'<circle cx="12" cy="12" r="9"/><path d="m10 8 6 4-6 4Z"/>',
      "pause":'<circle cx="12" cy="12" r="9"/><path d="M10 8v8M14 8v8"/>',
      "speaker-high":'<path d="M4 10v4h4l5 4V6l-5 4Z"/><path d="M16 9a5 5 0 0 1 0 6M18 6a9 9 0 0 1 0 12"/>',
      "microphone":'<rect x="9" y="3" width="6" height="11" rx="3"/><path d="M5 11a7 7 0 0 0 14 0M12 18v3M8 21h8"/>',
      "camera":'<path d="M8 6 9.5 4h5L16 6h3a2 2 0 0 1 2 2v10a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2Z"/><circle cx="12" cy="13" r="4"/>',
      "shopping-cart":'<path d="M3 4h2l2 12h10l3-8H7"/><circle cx="9" cy="20" r="1"/><circle cx="17" cy="20" r="1"/>',
      "shopping-bag":'<path d="M6 8h12l1 12H5Z"/><path d="M9 8a3 3 0 0 1 6 0"/>',
      "credit-card":'<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 10h18M7 15h4"/>',
      "currency-dollar":'<path d="M12 3v18M16 7c-1-1-3-2-5-1.5S8 7 8 9s2 3 4 3 4 1 4 3-2 3.5-5 3-4-1.5-5-2.5"/>',
      "tag":'<path d="M3 12V5h7l11 11-5 5Z"/><circle cx="7.5" cy="8.5" r="1.5"/>',
      "gift":'<rect x="4" y="9" width="16" height="11" rx="1"/><path d="M4 13h16M12 9v11"/><path d="M12 9c-4 0-5-5-2-5 2 0 2 5 2 5Zm0 0c4 0 5-5 2-5-2 0-2 5-2 5Z"/>',
      "percent":'<path d="M19 5 5 19"/><circle cx="7" cy="7" r="2"/><circle cx="17" cy="17" r="2"/>',
      "chart-bar":'<path d="M4 20V4M4 20h17"/><rect x="7" y="11" width="3" height="6"/><rect x="12" y="7" width="3" height="10"/><rect x="17" y="13" width="3" height="4"/>',
      "chart-pie":'<path d="M12 3v9h9"/><path d="M20 15A9 9 0 1 1 9 4"/>',
      "trend-up":'<path d="m3 17 6-6 4 4 8-8"/><path d="M15 7h6v6"/>',
      "trend-down":'<path d="m3 7 6 6 4-4 8 8"/><path d="M15 17h6v-6"/>',
      "activity":'<path d="M3 12h4l2-7 4 14 2-7h6"/>',
      "database":'<ellipse cx="12" cy="5" rx="8" ry="3"/><path d="M4 5v6c0 1.7 3.6 3 8 3s8-1.3 8-3V5"/><path d="M4 11v6c0 1.7 3.6 3 8 3s8-1.3 8-3v-6"/>',
      "file":'<path d="M6 3h8l4 4v14H6Z"/><path d="M14 3v5h4"/>',
      "file-text":'<path d="M6 3h8l4 4v14H6Z"/><path d="M14 3v5h4M9 12h6M9 16h6"/>',
      "folder":'<path d="M3 7h7l2 2h9v10H3Z"/>',
      "folder-open":'<path d="M3 19 6 9h15l-3 10Z"/><path d="M3 19V7h7l2 2"/>',
      "paperclip":'<path d="m21 11-8 8a6 6 0 0 1-8.5-8.5l8-8a4 4 0 0 1 5.7 5.7l-8 8a2 2 0 1 1-2.8-2.8l7.2-7.2"/>',
      "link":'<path d="M10 13a5 5 0 0 0 7 0l2-2a5 5 0 0 0-7-7l-1 1"/><path d="M14 11a5 5 0 0 0-7 0l-2 2a5 5 0 0 0 7 7l1-1"/>',
      "clipboard":'<path d="M9 4h6l1 3H8Z"/><rect x="5" y="6" width="14" height="15" rx="2"/>',
      "grid-four":'<rect x="4" y="4" width="6" height="6"/><rect x="14" y="4" width="6" height="6"/><rect x="4" y="14" width="6" height="6"/><rect x="14" y="14" width="6" height="6"/>',
      "list-bullets":'<path d="M9 7h11M9 12h11M9 17h11"/><circle cx="5" cy="7" r="1"/><circle cx="5" cy="12" r="1"/><circle cx="5" cy="17" r="1"/>',
      "columns":'<rect x="4" y="5" width="16" height="14" rx="2"/><path d="M12 5v14"/>',
      "arrows-out":'<path d="M8 3H3v5M16 3h5v5M8 21H3v-5M16 21h5v-5M3 3l6 6M21 3l-6 6M3 21l6-6M21 21l-6-6"/>',
      "arrows-in":'<path d="M9 9H4V4M15 9h5V4M9 15H4v5M15 15h5v5M4 4l6 6M20 4l-6 6M4 20l6-6M20 20l-6-6"/>',
      "sidebar":'<rect x="4" y="5" width="16" height="14" rx="2"/><path d="M9 5v14"/>',
      "heart":'<path d="M20 9c0 5-8 10-8 10S4 14 4 9a4 4 0 0 1 7-2 4 4 0 0 1 9 2Z"/>',
      "star":'<path d="m12 3 2.8 5.7 6.2.9-4.5 4.4 1.1 6.2-5.6-3-5.6 3 1.1-6.2L3 9.6l6.2-.9Z"/>',
      "thumbs-up":'<path d="M7 10v10H4V10Z"/><path d="M7 10 12 3c1.5 0 2.5 1.4 2 3l-1 3h6a2 2 0 0 1 2 2l-2 7a2 2 0 0 1-2 2H7"/>',
      "thumbs-down":'<path d="M7 14V4H4v10Z"/><path d="M7 14l5 7c1.5 0 2.5-1.4 2-3l-1-3h6a2 2 0 0 0 2-2l-2-7a2 2 0 0 0-2-2H7"/>',
      "bookmark":'<path d="M6 4h12v17l-6-4-6 4Z"/>',
      "flag":'<path d="M5 21V4h12l-1 5 1 5H5"/>',
      "device-mobile":'<rect x="8" y="3" width="8" height="18" rx="2"/><path d="M11 18h2"/>',
      "device-tablet":'<rect x="6" y="3" width="12" height="18" rx="2"/><path d="M11 18h2"/>',
      "monitor":'<rect x="3" y="4" width="18" height="12" rx="2"/><path d="M8 21h8M12 16v5"/>',
      "laptop":'<path d="M5 5h14v11H5Z"/><path d="M3 19h18"/>',
      "printer":'<path d="M7 8V4h10v4"/><rect x="5" y="14" width="14" height="7"/><path d="M5 18H3v-7h18v7h-2"/>',
      "lock":'<rect x="5" y="10" width="14" height="11" rx="2"/><path d="M8 10V7a4 4 0 0 1 8 0v3"/>',
      "lock-open":'<rect x="5" y="10" width="14" height="11" rx="2"/><path d="M8 10V7a4 4 0 0 1 7-2.6"/>',
      "shield":'<path d="M12 3 20 6v6c0 5-3.4 8-8 9-4.6-1-8-4-8-9V6Z"/>',
      "key":'<circle cx="8" cy="15" r="4"/><path d="M11 12 21 2M16 7l2 2M18 5l2 2"/>',
      "eye":'<path d="M3 12s3-6 9-6 9 6 9 6-3 6-9 6-9-6-9-6Z"/><circle cx="12" cy="12" r="2.5"/>',
      "eye-slash":'<path d="M3 12s3-6 9-6c2.1 0 3.8.7 5.2 1.6M21 12s-3 6-9 6c-2 0-3.7-.6-5-1.5M4 4l16 16"/><path d="M10.5 10.5a2.5 2.5 0 0 0 3 3"/>',
      "map-pin":'<path d="M12 21s7-6 7-12A7 7 0 0 0 5 9c0 6 7 12 7 12Z"/><circle cx="12" cy="9" r="2.5"/>',
      "map":'<path d="m9 18-6 3V6l6-3 6 3 6-3v15l-6 3Z"/><path d="M9 3v15M15 6v15"/>',
      "compass":'<circle cx="12" cy="12" r="9"/><path d="m15 9-2 6-6 2 2-6Z"/>',
      "globe":'<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3a14 14 0 0 1 0 18M12 3a14 14 0 0 0 0 18"/>',
      "calendar":'<rect x="4" y="5" width="16" height="15" rx="2"/><path d="M8 3v4M16 3v4M4 10h16"/>',
      "arrows-clockwise":'<path d="M19 8a7 7 0 0 0-12-3l-2 2"/><path d="M5 3v4h4M5 16a7 7 0 0 0 12 3l2-2"/><path d="M19 21v-4h-4"/>',
      "arrow-counter-clockwise":'<path d="M7 7H3V3"/><path d="M3 7a9 9 0 1 1 3 6.7"/>',
      "arrow-clockwise":'<path d="M17 7h4V3"/><path d="M21 7a9 9 0 1 0-3 6.7"/>',
      "code":'<path d="m8 8-4 4 4 4M16 8l4 4-4 4M14 4l-4 16"/>',
      "terminal":'<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m7 9 3 3-3 3M12 15h5"/>',
      "git-branch":'<circle cx="6" cy="5" r="2"/><circle cx="18" cy="6" r="2"/><circle cx="6" cy="19" r="2"/><path d="M6 7v10M8 19c6 0 10-4 10-11"/>',
      "github-logo":'<path d="M9 19c-5 1.5-5-2-7-2m14 4v-3.5c0-1 .3-1.7 1-2.3 3-.3 6-1.5 6-6A4.7 4.7 0 0 0 21.7 6c.2-1-.1-2-.5-3 0 0-1.4-.4-4 1.5a13 13 0 0 0-7 0C7.6 2.6 6.2 3 6.2 3c-.4 1-.7 2-.5 3A4.7 4.7 0 0 0 4.4 9.2c0 4.5 3 5.7 6 6-.5.5-.8 1.2-.9 2V21"/>',
      "bold-typography-icon-system":'<path d="M6 5h7a4 4 0 0 1 0 8H6Z"/><path d="M6 13h8a4 4 0 0 1 0 8H6ZM6 5v16"/>',
      "cyberpunk-icon-system":'<path d="M4 12 9 4h6l5 8-5 8H9Z"/><path d="M9 12h6M12 9v6"/>',
      "academia-icon-system":'<path d="M5 5h12a2 2 0 0 1 2 2v14H7a2 2 0 0 1-2-2Z"/><path d="M7 5v14M10 9h6M10 13h5"/>',
      "web3-bitcoin-icon-system":'<circle cx="12" cy="12" r="9"/><path d="M10 6v12M14 6v12M9 8h5a2 2 0 0 1 0 4H9h6a2 2 0 0 1 0 4H9"/>',
      "icon-fallback-rules":'<path d="M4 12 8 8l4 4 4-4 4 4v8H4Z"/><path d="M8 16h8M12 8v8"/>'
    });
    function chartFrame(label,inner){return `<svg viewBox="0 0 180 120" role="img" aria-label="${esc(label)}" data-vdl-chart-specimen="true"><path d="M18 12v92h148" stroke="rgba(244,240,232,.32)" fill="none"/><text x="18" y="116" fill="#9c9aa3" font-size="7" font-family="monospace">${esc(label).slice(0,24)}</text>${inner}</svg>`}
    function axisSvg(c,path,label){return chartFrame(label,`<path d="${path}" fill="none" stroke="#d7ff3f" stroke-width="3"/><path d="${path} L171 104 L18 104Z" fill="#d7ff3f" opacity=".12"/><circle cx="131" cy="43" r="4" fill="#ff5b3a"/>`)}
    function barSvg(c,vals,label,dir='vertical'){return chartFrame(label,vals.map((h,j)=>dir==='horizontal'?`<rect x="24" y="${18+j*13}" width="${h}" height="8" rx="2" fill="${j%3===1?'#ff5b3a':'#d7ff3f'}"/>`:`<rect x="${28+j*20}" y="${104-h*.75}" width="12" height="${h*.75}" rx="2" fill="${j%3===1?'#ff5b3a':'#d7ff3f'}"/>`).join(''))}
    function donutSvg(c,label){return chartFrame(label,`<circle cx="92" cy="58" r="35" stroke="#2e2e35" stroke-width="20" fill="none"/><circle cx="92" cy="58" r="35" stroke="#d7ff3f" stroke-width="20" fill="none" stroke-dasharray="132 220" transform="rotate(-90 92 58)"/><circle cx="92" cy="58" r="35" stroke="#ff5b3a" stroke-width="20" fill="none" stroke-dasharray="48 220" stroke-dashoffset="-132" transform="rotate(-90 92 58)"/><text x="82" y="63" fill="#f4f0e8" font-size="15">5</text>`)}
    function scatterSvg(c,label){return chartFrame(label,Array.from({length:24},(_,j)=>`<circle cx="${26+(j*37)%132}" cy="${20+(j*29)%78}" r="${2+(j%5)}" fill="${j%4===0?'#ff5b3a':j%3?'#d7ff3f':'#8a7dff'}" opacity=".76"/>`).join(''))}
    function heatSvg(c,label){return chartFrame(label,Array.from({length:42},(_,j)=>`<rect x="${24+(j%7)*18}" y="${16+Math.floor(j/7)*14}" width="14" height="10" rx="1.5" fill="${j%5===0?'#ff5b3a':'#d7ff3f'}" opacity="${.18+(j%6)*.13}"/>`).join(''))}
    function mapSvg(c,label){return chartFrame(label,`<path d="M55 23 80 17 96 35 122 29 143 51 126 83 91 92 61 78 39 55Z" fill="#222833" stroke="#8a7dff"/><circle cx="74" cy="45" r="12" fill="#d7ff3f" opacity=".7"/><circle cx="116" cy="63" r="18" fill="#ff5b3a" opacity=".55"/><circle cx="91" cy="75" r="7" fill="#43d6d1" opacity=".8"/>`)}
    function funnelSvg(c,label){return chartFrame(label,[120,92,64,39].map((w,j)=>`<path d="M${90-w/2} ${19+j*20}h${w}l-10 14H${100-w/2}Z" fill="${j===2?'#ff5b3a':'#d7ff3f'}" opacity="${1-j*.15}"/>`).join(''))}
    function gaugeSvg(c,label){return chartFrame(label,`<path d="M48 82a42 42 0 0 1 84 0" stroke="#2e2e35" stroke-width="14" fill="none"/><path d="M48 82a42 42 0 0 1 70-31" stroke="#d7ff3f" stroke-width="14" fill="none"/><path d="M90 82 119 55" stroke="#ff5b3a" stroke-width="3"/><circle cx="90" cy="82" r="5" fill="#f4f0e8"/>`)}
    function forecastSvg(c,label){return chartFrame(label,`<path d="M22 82 C48 75 57 48 79 61 S113 82 134 44 S159 51 170 31" fill="none" stroke="#d7ff3f" stroke-width="3"/><path d="M79 50 C112 70 133 28 170 20 L170 45 C135 63 114 93 79 72Z" fill="#8a7dff" opacity=".25"/><path d="M79 61 C113 82 134 44 170 31" stroke="#8a7dff" stroke-dasharray="5 5" fill="none"/>`)}
    function anomalySvg(c,label){return chartFrame(label,`<path d="M18 84 C40 77 53 79 72 75 S101 76 112 28 S141 75 166 67" fill="none" stroke="#d7ff3f" stroke-width="3"/><circle cx="112" cy="28" r="7" fill="none" stroke="#ff5b3a" stroke-width="3"/><path d="M106 18h12" stroke="#ff5b3a"/>`)}
    function treemapSvg(c,label){return chartFrame(label,`<rect x="28" y="18" width="124" height="82" fill="#1b1b20" stroke="#444"/><rect x="28" y="18" width="58" height="82" fill="#d7ff3f"/><rect x="88" y="18" width="64" height="34" fill="#8a7dff"/><rect x="88" y="54" width="31" height="46" fill="#ff5b3a"/><rect x="121" y="54" width="31" height="46" fill="#43d6d1"/>`)}
    function sankeySvg(c,label){return chartFrame(label,`<path d="M35 35 C70 35 78 70 116 70 S145 44 160 44" stroke="#d7ff3f" stroke-width="14" fill="none" opacity=".6"/><path d="M35 76 C72 76 82 49 116 49 S144 85 160 85" stroke="#8a7dff" stroke-width="9" fill="none" opacity=".7"/><rect x="28" y="25" width="14" height="60" fill="#f4f0e8"/><rect x="154" y="34" width="14" height="58" fill="#f4f0e8"/>`)}
    function waterfallSvg(c,label){let y=86;return chartFrame(label,[28,-12,19,-22,31,-9].map((v,j)=>{const h=Math.abs(v)*1.5,top=v>0?y-h:y;y-=v;return `<rect x="${27+j*21}" y="${top}" width="14" height="${h}" fill="${v>0?'#d7ff3f':'#ff5b3a'}"/><path d="M${41+j*21} ${top+(v>0?h:0)}h7" stroke="#666"/>`}).join(''))}
    function radarSvg(c,label){return chartFrame(label,`<path d="M90 16 145 50 124 102 56 102 35 50Z" fill="none" stroke="#444"/><path d="M90 31 128 55 115 86 63 93 51 54Z" fill="#8a7dff" opacity=".38" stroke="#d7ff3f"/><path d="M90 16v86M35 50h110" stroke="#333"/>`)}
    function candlestickSvg(c,label){return chartFrame(label,Array.from({length:9},(_,j)=>{const x=30+j*14,up=j%3!==0,y=26+(j*9)%42,h=21+(j*7)%25;return `<path d="M${x+5} ${y-10}v${h+20}" stroke="${up?'#d7ff3f':'#ff5b3a'}"/><rect x="${x}" y="${up?y+h*.3:y}" width="10" height="${h}" fill="none" stroke="${up?'#d7ff3f':'#ff5b3a'}"/>`}).join(''))}
    function networkSvg(c,label){const nodes=[[38,36],[76,25],[112,42],[143,70],[88,88],[49,78]];return chartFrame(label,nodes.map((a,i)=>nodes.slice(i+1).map((b,j)=>((i+j)%2?`<path d="M${a[0]} ${a[1]} ${b[0]} ${b[1]}" stroke="#444"/>`:``)).join('')).join('')+nodes.map((n,j)=>`<circle cx="${n[0]}" cy="${n[1]}" r="${j%2?7:10}" fill="${j%3?'#d7ff3f':'#8a7dff'}"/>`).join(''))}
    function boxSvg(c,label){return chartFrame(label,[42,80,118].map((x,j)=>`<path d="M${x} 28v64M${x-12} 28h24M${x-12} 92h24"/><rect x="${x-15}" y="${44+j*4}" width="30" height="${28-j*3}" fill="#8a7dff" opacity=".45" stroke="#d7ff3f"/><path d="M${x-15} ${58+j*4}h30" stroke="#ff5b3a"/>`).join(''))}
    function bulletSvg(c,label){return chartFrame(label,[32,60,88].map((y,j)=>`<rect x="28" y="${y}" width="124" height="12" fill="#2e2e35"/><rect x="28" y="${y}" width="${68+j*21}" height="12" fill="#d7ff3f"/><path d="M${112+j*11} ${y-3}v18" stroke="#ff5b3a" stroke-width="3"/>`).join(''))}
    function waffleSvg(c,label){return chartFrame(label,Array.from({length:100},(_,j)=>`<rect x="${24+(j%10)*12}" y="${13+Math.floor(j/10)*9}" width="8" height="6" rx="1" fill="${j<67?'#d7ff3f':'#34343c'}"/>`).join(''))}
    function sunburstSvg(c,label){return chartFrame(label,`<circle cx="90" cy="59" r="12" fill="#f4f0e8"/><path d="M90 59 L90 20 A39 39 0 0 1 126 74Z" fill="#d7ff3f"/><path d="M90 59 L126 74 A39 39 0 0 1 52 76Z" fill="#8a7dff"/><path d="M90 59 L52 76 A39 39 0 0 1 90 20Z" fill="#ff5b3a"/><circle cx="90" cy="59" r="23" fill="none" stroke="#0e0e12" stroke-width="10"/>`)}
    function treeSvg(c,label){return chartFrame(label,`<rect x="70" y="15" width="40" height="18" rx="3" fill="#d7ff3f"/><path d="M90 33v14M45 47h90M45 47v13M90 47v13M135 47v13" stroke="#777"/><rect x="25" y="60" width="40" height="18" rx="3" fill="#8a7dff"/><rect x="70" y="60" width="40" height="18" rx="3" fill="#ff5b3a"/><rect x="115" y="60" width="40" height="18" rx="3" fill="#43d6d1"/>`)}
    function surfaceSvg(c,label){return chartFrame(label,Array.from({length:7},(_,r)=>Array.from({length:7},(_,col)=>`<path d="M${38+col*15} ${88-r*9-col*2}l12-5 12 5-12 5Z" fill="${(r+col)%3?'#8a7dff':'#d7ff3f'}" opacity="${.35+(r+col)/18}"/>`).join('')).join(''))}
    function streamSvg(c,label){return chartFrame(label,`<path d="M18 94 C42 72 52 83 72 61 S109 73 128 40 S151 48 170 25 L170 104H18Z" fill="#d7ff3f" opacity=".22"/><path d="M18 102 C52 82 77 91 99 70 S135 92 170 62 L170 104H18Z" fill="#8a7dff" opacity=".35"/><path d="M144 18h20M154 8v20" stroke="#ff5b3a"/>`)}
    function wordCloudSvg(c,label){const words=['fast','risk','love','angry','calm','joy','delay','trust'];return chartFrame(label,words.map((w,j)=>`<text x="${24+(j*39)%126}" y="${26+(j*23)%66}" fill="${j%3?'#d7ff3f':'#ff5b3a'}" font-size="${9+(j%4)*4}" font-family="serif">${w}</text>`).join(''))}
    function processSvg(c,label){return chartFrame(label,`<circle cx="32" cy="34" r="10" fill="#d7ff3f"/><circle cx="82" cy="34" r="10" fill="#8a7dff"/><circle cx="132" cy="34" r="10" fill="#ff5b3a"/><circle cx="60" cy="78" r="10" fill="#43d6d1"/><circle cx="116" cy="82" r="10" fill="#d7ff3f"/><path d="M42 34h30M92 34h30M39 42l14 27M70 78h36M122 75l9-31" stroke="#888" marker-end="url(#arrow)"/><defs><marker id="arrow" markerWidth="5" markerHeight="5" refX="4" refY="2.5" orient="auto"><path d="M0 0 5 2.5 0 5Z" fill="#888"/></marker></defs>`)}
    function chartSVG(c,i){const renderer=VDL_CHART_RENDERERS[i];if(!renderer)throw new Error('Unregistered Visual Decision Lab chart: '+i);return renderer(c).replace('<svg ',`<svg data-vdl-source-id="chart-${String(i+1).padStart(3,'0')}" data-source-path="${VDL_SOURCE_PATHS.charts}" `)}
    function iconSVG(name){const body=ICON_PATHS[name];if(!body)throw new Error('Unregistered Visual Decision Lab icon: '+name);return `<svg viewBox="0 0 24 24" aria-hidden="true" data-vdl-icon-specimen="true" data-icon-name="${esc(name)}">${body}</svg>`}
    function vdlRecordHTML(row,fields){return `<section class="vdl-record"><b>Complete source metadata</b><dl>${fields.map(field=>`<dt>${esc(field)}</dt><dd>${inline(row[field]||'')}</dd>`).join('')}</dl></section>`}
    function vdlSourceHTML(path,recordId){const note=noteByPath.get(path);return `<section class="vdl-source"><div><b>Source note</b><span>${esc(path)}</span></div><div><b>Source hash</b><span>${esc(note?.sha256?.slice(0,16)||'embedded')}</span></div><div><b>Record</b><span>${esc(recordId)}</span></div><div><b>Retrieved</b><span>${esc(DATA.meta.retrieved)}</span></div></section>`}
    function openChartSpecimen(c,i,trigger){const id=`chart-${String(i+1).padStart(3,'0')}`,visual=chartSVG(c,i),guide=`<section class="vdl-guidance"><b>Practical usage guidance</b><p><strong>Use:</strong> ${inline(c['When to Use'])}</p><p><strong>Avoid:</strong> ${inline(c['When NOT to Use'])}</p><p><strong>Library:</strong> ${inline(c['Library Recommendation'])}. <strong>Accessibility:</strong> ${inline(c['Accessibility Grade'])}. <strong>Secondary:</strong> ${inline(c['Secondary Options'])}.</p></section>`;openVisual(c['Best Chart Type'],'chart',visual,visualBrief(c,['When to Use','Data Type']),'UI UX Pro Max / charts.csv',[c['Data Type'],`Accessibility ${c['Accessibility Grade']}`,c['Library Recommendation']],stage=>{});$('#drawerBody .visual-detail-caption').insertAdjacentHTML('beforeend',`<div class="vdl-inspector">${vdlSourceHTML(VDL_SOURCE_PATHS.charts,id)}${guide}${vdlRecordHTML(c,VDL_CHART_SOURCE_FIELDS)}</div>`)}
    function openIconSpecimen(ic,i,trigger){const id=`icon-${String(i+1).padStart(3,'0')}`,visual=`<div class="icon-expanded">${iconSVG(ic['Icon Name'])}</div>`,guide=`<section class="vdl-guidance"><b>Practical usage guidance</b><p>${inline(ic['Best For'])}</p><p><strong>Keywords:</strong> ${inline(ic.Keywords)}. <strong>Library:</strong> ${inline(ic.Library)}. <strong>Style:</strong> ${inline(ic.Style)}.</p><p>Pair icon-only controls with accessible names; decorative icons should be hidden from assistive tech.</p></section>`;openVisual(ic['Icon Name'],'icon',visual,visualBrief(ic,['Best For','Keywords','Category']),'UI UX Pro Max / icons.csv',[ic.Category,ic.Library,ic.Style],stage=>{});$('#drawerBody .visual-detail-caption').insertAdjacentHTML('beforeend',`<div class="vdl-inspector">${vdlSourceHTML(VDL_SOURCE_PATHS.icons,id)}${guide}${vdlRecordHTML(ic,VDL_ICON_SOURCE_FIELDS)}</div>`)}
    const charts=DATA.datasets['charts.csv']||[];
    $('#chartGallery').innerHTML=charts.map((c,i)=>`<button class="chart-card" data-chart="${i}" data-chart-id="chart-${String(i+1).padStart(3,'0')}" data-source-path="${VDL_SOURCE_PATHS.charts}" aria-label="Inspect ${esc(c['Best Chart Type'])}">${chartSVG(c,i)}<strong>${esc(c['Best Chart Type'])}</strong><small>${esc(c['Data Type'])}</small><em>${esc(c['Accessibility Grade'])} · ${esc((c['Library Recommendation']||'').split(',')[0])}</em></button>`).join('');
    $$('[data-chart]').forEach(b=>b.addEventListener('click',()=>openChartSpecimen(charts[+b.dataset.chart],+b.dataset.chart,b)));
    const icons=DATA.datasets['icons.csv']||[];
    const iconCategoryColors=new Map([...new Set(icons.map(icon=>icon.Category))].map((category,i)=>[category,['#d7ff3f','#ff5b3a','#8a7dff','#43d6d1','#ffcf4a','#ff75b5','#5ca8ff'][i%7]]));
    $('#iconGallery').innerHTML=icons.map((ic,i)=>`<button class="icon-card" data-icon="${i}" data-icon-id="icon-${String(i+1).padStart(3,'0')}" data-source-path="${VDL_SOURCE_PATHS.icons}" style="--icon-color:${iconCategoryColors.get(ic.Category)}" aria-label="Inspect ${esc(ic['Icon Name'])}">${iconSVG(ic['Icon Name'])}<span>${esc(ic['Icon Name'])}</span></button>`).join('');
    $$('[data-icon]').forEach(b=>b.addEventListener('click',()=>openIconSpecimen(icons[+b.dataset.icon],+b.dataset.icon,b)));
    const visualizedDatasets=new Set(['styles.csv','colors.csv','typography.csv','products.csv','landing.csv','charts.csv','icons.csv','motion.csv','google-fonts.csv']);
    const knowledge=[];Object.entries(DATA.datasets).forEach(([dataset,rows])=>{if(!visualizedDatasets.has(dataset))rows.forEach((row,index)=>knowledge.push({dataset,row,index}))});
    const kdColors=['#d7ff3f','#ff5b3a','#8a7dff','#43d6d1','#ffcf4a','#ff75b5','#5ca8ff'];const kdMap=new Map();Object.keys(DATA.datasets).filter(k=>!visualizedDatasets.has(k)).forEach((k,i)=>kdMap.set(k,kdColors[i%kdColors.length]));
    function knowledgeLabel(k){return k.row.Issue||k.row.Guideline||k.row.Category||k.row.Rule||k.dataset}
    function knowledgeSource(k){if(k.dataset==='ux-guidelines.csv')return VDL_SOURCE_PATHS.ux;if(k.dataset==='app-interface.csv')return VDL_SOURCE_PATHS.app;if(k.dataset.startsWith('stacks/'))return VDL_SOURCE_PATHS.stacks;return `UI UX Pro Max/${k.dataset}`}
    $('#knowledgeCount').textContent=`${fmt(knowledge.length)} source-bound rule tiles`;
    $('#knowledgeWall').innerHTML=knowledge.map((k,i)=>{const label=knowledgeLabel(k),sev=norm(k.row.Severity||'normal'),glyph=(label.match(/[A-Za-z0-9]/)||['?'])[0].toUpperCase();return `<button class="knowledge-tile" data-knowledge="${i}" data-severity="${esc(sev)}" data-source-path="${esc(knowledgeSource(k))}" style="--kd:${kdMap.get(k.dataset)}" aria-label="${esc(label)}">${esc(glyph)}</button>`}).join('');
    $$('[data-knowledge]').forEach(b=>b.addEventListener('click',()=>{const k=knowledge[+b.dataset.knowledge],source=knowledgeSource(k),title=knowledgeLabel(k);detailObject(title,{Source:source,Dataset:k.dataset,Record:k.index+1,...k.row},k.dataset)}));
    $('#knowledgeLegend').innerHTML=[...kdMap.entries()].map(([k,c])=>`<span style="border-color:${c};color:${c}">${esc(k.replace('stacks/','').replace('.csv',''))} · ${DATA.datasets[k].length}</span>`).join('');
    const stacks=Object.keys(DATA.datasets).filter(k=>k.startsWith('stacks/'));
    function stackTitle(k){return k.replace('stacks/','').replace('.csv','')}
    $('#stackCloud').innerHTML=stacks.map(k=>{const rows=DATA.datasets[k],top=rows.find(row=>/access|performance|hydration|state|animation|theme/i.test(text(row)))||rows[0]||{};return `<button class="stack-chip" data-stack="${esc(k)}" data-source-path="${VDL_SOURCE_PATHS.stacks}"><strong>${esc(stackTitle(k))}</strong><span>${rows.length} rules · ${esc(top.Category||top.Guideline||'implementation')}</span><i>${esc((top.Do||top.Description||'Open source-bound guidance').slice(0,84))}</i></button>`}).join('');
    $$('[data-stack]').forEach(b=>b.addEventListener('click',()=>{const k=b.dataset.stack,rows=DATA.datasets[k],name=stackTitle(k),body=`<h1>${esc(name)}</h1><p>${rows.length} stack-specific implementation rules from ${esc(k)}. The source index is ${esc(VDL_SOURCE_PATHS.stacks)}.</p>${vdlSourceHTML(VDL_SOURCE_PATHS.stacks,k)}<div class="stack-inspector-grid">${rows.map((x,i)=>`<article class="stack-rule-card"><b>Rule ${i+1} · ${esc(x.Category||'Stack')}</b><h3>${esc(x.Guideline||x.Issue||x.Category||name)}</h3><p>${inline(x.Description||'')}</p><p><strong>Do:</strong> ${inline(x.Do||'')}</p><p><strong>Do not:</strong> ${inline(x["Don't"]||x.Dont||'')}</p></article>`).join('')}</div>`;openDrawer(name,body,k)}));
    async function runVisualDecisionLabSmoke(){
      const failures=[],htmlSha256=DATA.meta?.htmlSha256||'';
      const chartCards=$$('.chart-card'),iconCards=$$('.icon-card'),knowledgeTiles=$$('.knowledge-tile'),stackCards=$$('.stack-chip');
      const chartFingerprints=chartCards.map(card=>card.querySelector('svg')?.innerHTML||'');
      const iconNames=icons.map(icon=>icon['Icon Name']);
      const missingIcons=iconNames.filter(name=>!ICON_PATHS[name]);
      const check=(name,condition,details={})=>{if(!condition)failures.push({name,details})};
      check('25 chart choices rendered',chartCards.length===25&&charts.length===25,{cards:chartCards.length,data:charts.length});
      check('105 interface icons rendered',iconCards.length===105&&icons.length===105,{cards:iconCards.length,data:icons.length});
      check('all icon rows have explicit paths',missingIcons.length===0,{missingIcons});
      check('chart renderers are one-to-one',new Set(chartFingerprints).size===25,{unique:new Set(chartFingerprints).size});
      check('knowledge wall preserves all non-dedicated records',knowledgeTiles.length===knowledge.length&&knowledge.length>0,{tiles:knowledgeTiles.length,data:knowledge.length});
      check('stack cards preserve all stack csvs',stackCards.length===stacks.length&&stacks.length===22,{cards:stackCards.length,stacks:stacks.length});
      const firstChart=chartCards[0],firstIcon=iconCards[0],firstKnowledge=knowledgeTiles[0],firstStack=stackCards[0];
      firstChart?.click();check('chart detail exposes complete metadata',!!$('#drawerBody .vdl-record')&&$('#drawerBody').textContent.includes('When NOT to Use'),{});
      closeDrawer();firstIcon?.click();check('icon detail exposes usage guidance',!!$('#drawerBody .vdl-record')&&$('#drawerBody').textContent.includes('Keywords'),{});
      closeDrawer();firstKnowledge?.click();check('knowledge tile opens source object',!!$('#drawerBody').textContent.includes('Dataset'),{});
      closeDrawer();firstStack?.click();check('stack detail opens rule cards',!!$('#drawerBody .stack-rule-card'),{});
      closeDrawer();
      return {passed:failures.length===0,total:25+105+knowledge.length+stacks.length,charts:chartCards.length,icons:iconCards.length,knowledge:knowledgeTiles.length,stacks:stackCards.length,failures};
    }
    window.runVisualDecisionLabSmoke=runVisualDecisionLabSmoke;
    if(new URLSearchParams(location.search).has('vdl-smoke'))runVisualDecisionLabSmoke().then(report=>{window.__visualDecisionLabSmokeReport=report;console.info('Visual Decision Lab smoke',report)});
