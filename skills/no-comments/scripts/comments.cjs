const fs = require('node:fs')
const { parse } = require('@babel/parser')

for (const file of process.argv.slice(2)) {
  try {
    const plugins = []
    if (/\.[cm]?tsx?$/i.test(file)) plugins.push('typescript')
    if (/\.(jsx?|tsx)$/i.test(file)) plugins.push('jsx')
    const source = fs.readFileSync(file, 'utf8')
    const tree = parse(source, { sourceType: 'unambiguous', plugins })
    for (const token of tree.comments)
      console.log(JSON.stringify([file, token.loc.start.line, token.value]))
  } catch (error) {
    console.error(file + ': ' + error.message)
    process.exitCode = 2
  }
}
