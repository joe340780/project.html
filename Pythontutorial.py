<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>GRC Graduate TransferHub Pro</title>
    <script src="https://cdn.tailwindcss.com"></script>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;600;700&display=swap" rel="stylesheet">
    <style> 
        body { font-family: 'Inter', sans-serif; background: #f1f5f9; color: #1e293b; }
        .card { background: white; border-radius: 12px; border: 1px solid #e2e8f0; transition: all 0.2s; }
    </style>
</head>
<body>

    <header class="bg-[#0e633d] text-white px-8 py-5 flex items-center justify-between shadow-md">
        <div class="flex items-center gap-3">
            <div>
                <h1 class="font-bold text-lg leading-none">GRC TransferHub <span class="font-light">Pro</span></h1>
                <p class="text-[10px] uppercase tracking-widest text-green-200">Post-Associate Degree Roadmap</p>
            </div>
        </div>
        <div class="text-[11px] font-bold bg-[#0a4d30] px-4 py-1.5 rounded-full border border-green-700">Status: AA Degree Met</div>
    </header>

    <div class="max-w-7xl mx-auto p-6 grid grid-cols-12 gap-8">
        <aside class="col-span-3">
            <div class="bg-white p-6 rounded-xl border border-slate-200">
                <label class="text-[10px] font-bold uppercase text-slate-400 block mb-2">My Target Pathway</label>
                <select id="select-major" onchange="renderPortal()" class="w-full bg-slate-50 border border-slate-200 p-2 rounded text-sm mb-4">
                    <option value="all">All Majors</option>
                    <option value="IT">IT</option>
                    <option value="CS">Computer Science</option>
                    <option value="Business">Business</option>
                    <option value="Psychology">Psychology</option>
                </select>
            </div>
        </aside>

        <main class="col-span-9">
            <div class="bg-white px-8 py-6 rounded-xl shadow-sm border border-slate-200 mb-6 flex justify-between items-center">
                <div>
                    <h2 class="font-bold text-xl">Destination Mapping</h2>
                    <p class="text-[10px] text-slate-400 uppercase tracking-wide">Expanded Major & Organization Registry</p>
                </div>
                <span id="count-display" class="text-4xl font-bold text-[#0e633d]">10</span>
            </div>
            <div id="matrix-grid" class="grid grid-cols-3 gap-6"></div>
        </main>
    </div>

    <script>
        const schools = [
            { name: 'UW Seattle', pop: '48k', req: 'COMPETITIVE | GPA: 2.5', ug: 'IT, CS, Business', grad: 'CS, Business', orgs: 'VSA, AI Club, Women in Tech' },
            { name: 'Western WA Univ', pop: '15k', req: 'ACCESSIBLE | GPA: 2.5', ug: 'IT, Business, Psychology', grad: 'Business', orgs: 'VSA, Cyber Club, Women in Tech' },
            { name: 'Gonzaga Univ', pop: '7k', req: 'HOLISTIC | GPA: 3', ug: 'Business, Psychology', grad: 'Business', orgs: 'VSA, AI Club' },
            { name: 'Univ of Oregon', pop: '23k', req: 'COMPETITIVE | GPA: 2.5', ug: 'Business, Psychology', grad: 'Business, Psychology', orgs: 'VSA, Women in Tech' },
            { name: 'Portland State', pop: '22k', req: 'ACCESSIBLE | GPA: 2.2', ug: 'IT, CS, Business', grad: 'CS, Business', orgs: 'VSA, Cyber Club, AI Club' },
            { name: 'Oregon State', pop: '35k', req: 'COMPETITIVE | GPA: 2.5', ug: 'IT, CS, Business', grad: 'CS, Business', orgs: 'VSA, Cyber Club, Women in Tech' },
            { name: 'UCLA', pop: '46k', req: 'HIGHLY COMPETITIVE | GPA: 3.4', ug: 'CS, Business', grad: 'CS, Business', orgs: 'VSA, AI Club, Women in Tech' },
            { name: 'USC', pop: '49k', req: 'SELECTIVE | GPA: 3.5', ug: 'CS, Business, Psychology', grad: 'CS, Business, Psychology', orgs: 'VSA, Cyber Club, AI Club' },
            { name: 'UC Davis', pop: '39k', req: 'COMPETITIVE | GPA: 3.2', ug: 'CS, Business, Psychology', grad: 'CS, Business', orgs: 'VSA, Women in Tech, Cyber Club' },
            { name: 'UC Berkeley', pop: '45k', req: 'HIGHLY COMPETITIVE | GPA: 3.4', ug: 'CS, Business', grad: 'CS, Business', orgs: 'VSA, AI Club, Women in Tech' }
        ];

        function renderPortal() {
            const grid = document.getElementById('matrix-grid');
            grid.innerHTML = schools.map(s => `
                <div class="card p-6 min-h-[220px]">
                    <div class="flex justify-between items-start mb-2">
                        <h4 class="font-bold text-md text-slate-800">${s.name}</h4>
                        <span class="text-[10px] font-bold bg-slate-100 px-2 py-1 rounded">${s.pop}</span>
                    </div>
                    <p class="text-[10px] font-bold text-[#0e633d] mb-4">${s.req}</p>
                    <div class="space-y-3 pt-3 border-t border-slate-100">
                        <div><p class="text-[9px] font-bold text-slate-400 uppercase">UG PROGRAMS:</p><p class="text-[11px] font-medium">${s.ug}</p></div>
                        <div><p class="text-[9px] font-bold text-slate-400 uppercase">GRAD PROGRAMS:</p><p class="text-[11px] font-medium">${s.grad}</p></div>
                        <div><p class="text-[9px] font-bold text-slate-400 uppercase">STUDENT ORGS:</p><p class="text-[11px] font-medium text-[#0e633d]">${s.orgs}</p></div>
                    </div>
                </div>
            `).join('');
        }
        renderPortal();
    </script>
</body>
</html>