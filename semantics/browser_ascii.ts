'use t2 static'
import {utf16Units,utf16String} from './text_units.ts'
// Browser ASCII casing preserves every non-ASCII UTF-16 unit unchanged.
export function jsBrowserAsciiLower(value:string):string {
 const units=utf16Units(value)
 for(let i=0;i<units.length;i++)if(units[i]>=65&&units[i]<=90)units[i]+=32
 return utf16String(units,0,units.length)
}
export function jsBrowserAsciiUpper(value:string):string {
 const units=utf16Units(value)
 for(let i=0;i<units.length;i++)if(units[i]>=97&&units[i]<=122)units[i]-=32
 return utf16String(units,0,units.length)
}
