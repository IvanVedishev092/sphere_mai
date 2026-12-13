from pathlib import Path
import xml.etree.ElementTree as ET


class ResultWriter:

    def save(self, frequencies, wavelengths, rcs, filename):
        root = ET.Element('data')
        for f, wavelength, sigma in zip(frequencies, wavelengths, rcs):
            row = ET.SubElement(root, 'row')
            ET.SubElement(row, 'freq').text = f'{f:.15g}'
            ET.SubElement(row, 'lambda').text = f'{wavelength:.15g}'
            ET.SubElement(row, 'rcs').text = f'{sigma:.15g}'
        ET.indent(root, space='    ')
        body = ET.tostring(root, encoding='unicode')
        Path(filename).write_text(
            '<?xml version="1.1" encoding="UTF-8" ?>\n' + body + '\n',
            encoding='utf-8'
        )
